#!/usr/bin/env python3
"""
Deploy updated content to Hostinger via FTP/SFTP
"""
import os
import sys
from pathlib import Path
import logging
from ftplib import FTP, FTP_TLS
from typing import List
import glob

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class HostingerDeployer:
    """Deploy files to Hostinger hosting"""
    
    def __init__(self, host: str = None, username: str = None, password: str = None, 
                 port: int = 21, use_tls: bool = True):
        """
        Initialize deployer with FTP credentials
        Credentials should ideally come from environment variables for security
        """
        self.host = host or os.getenv('FTP_HOST')
        self.username = username or os.getenv('FTP_USERNAME')
        self.password = password or os.getenv('FTP_PASSWORD')
        self.port = port or int(os.getenv('FTP_PORT', 21))
        self.use_tls = use_tls
        
        if not all([self.host, self.username, self.password]):
            raise ValueError("FTP credentials not provided. Set FTP_HOST, FTP_USERNAME, FTP_PASSWORD environment variables")
        
        self.ftp = None
    
    def connect(self):
        """Establish FTP connection"""
        try:
            logger.info(f"Connecting to {self.host}:{self.port}...")
            
            if self.use_tls:
                self.ftp = FTP_TLS()
                self.ftp.connect(self.host, self.port)
                self.ftp.login(self.username, self.password)
                self.ftp.prot_p()  # Secure data connection
            else:
                self.ftp = FTP()
                self.ftp.connect(self.host, self.port)
                self.ftp.login(self.username, self.password)
            
            logger.info(f"✓ Connected successfully")
            logger.info(f"Current directory: {self.ftp.pwd()}")
            
        except Exception as e:
            logger.error(f"Failed to connect: {e}")
            raise
    
    def disconnect(self):
        """Close FTP connection"""
        if self.ftp:
            try:
                self.ftp.quit()
                logger.info("✓ Disconnected")
            except:
                self.ftp.close()
    
    def change_directory(self, remote_dir: str):
        """Change to remote directory, create if doesn't exist"""
        try:
            self.ftp.cwd(remote_dir)
            logger.info(f"Changed to directory: {remote_dir}")
        except Exception as e:
            logger.info(f"Directory {remote_dir} not found, creating...")
            try:
                self.ftp.mkd(remote_dir)
                self.ftp.cwd(remote_dir)
                logger.info(f"✓ Created and changed to: {remote_dir}")
            except Exception as e2:
                logger.error(f"Failed to create directory: {e2}")
                raise
    
    def upload_file(self, local_path: Path, remote_path: str = None):
        """Upload a single file"""
        if remote_path is None:
            remote_path = local_path.name
        
        try:
            with open(local_path, 'rb') as f:
                self.ftp.storbinary(f'STOR {remote_path}', f)
            logger.info(f"✓ Uploaded: {local_path.name} -> {remote_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to upload {local_path}: {e}")
            return False
    
    def upload_directory(self, local_dir: Path, remote_dir: str = ''):
        """Upload entire directory recursively"""
        if not local_dir.exists():
            logger.error(f"Local directory not found: {local_dir}")
            return False
        
        uploaded_count = 0
        failed_count = 0
        
        for item in local_dir.rglob('*'):
            if item.is_file():
                # Calculate relative path
                rel_path = item.relative_to(local_dir)
                remote_path = str(Path(remote_dir) / rel_path).replace('\\', '/')
                
                # Create remote directories if needed
                remote_parent = str(Path(remote_path).parent).replace('\\', '/')
                if remote_parent and remote_parent != '.':
                    self._ensure_remote_dir(remote_parent)
                
                # Upload file
                if self.upload_file(item, remote_path):
                    uploaded_count += 1
                else:
                    failed_count += 1
        
        logger.info(f"Upload summary: {uploaded_count} succeeded, {failed_count} failed")
        return failed_count == 0
    
    def _ensure_remote_dir(self, remote_dir: str):
        """Ensure remote directory exists"""
        parts = remote_dir.split('/')
        current = ''
        
        for part in parts:
            if not part:
                continue
            
            current = f"{current}/{part}" if current else part
            
            try:
                self.ftp.cwd(current)
            except:
                try:
                    self.ftp.mkd(current)
                except:
                    pass  # Directory might already exist
        
        # Return to root
        self.ftp.cwd('/')
    
    def deploy_updates(self, output_dir: Path, remote_base_dir: str = 'public_html/api'):
        """Deploy generated update files to Hostinger"""
        logger.info("=" * 60)
        logger.info("Starting deployment to Hostinger...")
        logger.info("=" * 60)
        
        if not output_dir.exists():
            logger.error(f"Output directory not found: {output_dir}")
            return False
        
        try:
            self.connect()
            
            # Ensure base directory exists
            self._ensure_remote_dir(remote_base_dir)
            self.ftp.cwd(remote_base_dir)
            
            # Upload all files from output directory
            success = True
            for file_path in output_dir.glob('*.*'):
                if file_path.is_file():
                    if not self.upload_file(file_path, file_path.name):
                        success = False
            
            if success:
                logger.info("=" * 60)
                logger.info("✓ Deployment completed successfully!")
                logger.info("=" * 60)
            else:
                logger.warning("Deployment completed with some errors")
            
            return success
            
        except Exception as e:
            logger.error(f"Deployment failed: {e}")
            return False
        finally:
            self.disconnect()


def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Deploy to Hostinger via FTP')
    parser.add_argument('--output-dir', help='Output directory to deploy', 
                       default=str(Path(__file__).parent.parent / 'output'))
    parser.add_argument('--remote-dir', help='Remote directory on Hostinger',
                       default='public_html/api')
    parser.add_argument('--host', help='FTP host (or set FTP_HOST env var)', default=None)
    parser.add_argument('--username', help='FTP username (or set FTP_USERNAME env var)', default=None)
    parser.add_argument('--password', help='FTP password (or set FTP_PASSWORD env var)', default=None)
    parser.add_argument('--no-tls', action='store_true', help='Disable TLS/SSL')
    parser.add_argument('--test', action='store_true', help='Test connection only')
    
    args = parser.parse_args()
    
    try:
        deployer = HostingerDeployer(
            host=args.host,
            username=args.username,
            password=args.password,
            use_tls=not args.no_tls
        )
        
        if args.test:
            logger.info("Testing FTP connection...")
            deployer.connect()
            logger.info("✓ Connection test successful!")
            deployer.disconnect()
            return 0
        
        output_dir = Path(args.output_dir)
        success = deployer.deploy_updates(output_dir, args.remote_dir)
        
        return 0 if success else 1
    
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
