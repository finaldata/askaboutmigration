#!/usr/bin/env python3
"""
Simple validation script to check project structure
"""
import os
import sys
from pathlib import Path
import json

def check_file_exists(filepath, description):
    """Check if file exists"""
    if Path(filepath).exists():
        print(f"✓ {description}: {filepath}")
        return True
    else:
        print(f"✗ {description} NOT FOUND: {filepath}")
        return False

def validate_config():
    """Validate configuration file"""
    config_path = Path('config/sources.json')
    if not config_path.exists():
        print(f"✗ Config file not found: {config_path}")
        return False
    
    try:
        with open(config_path) as f:
            config = json.load(f)
        
        # Check structure
        if 'sources' not in config:
            print("✗ Config missing 'sources' key")
            return False
        
        if 'settings' not in config:
            print("✗ Config missing 'settings' key")
            return False
        
        countries = config['sources'].keys()
        print(f"✓ Config valid. Countries configured: {', '.join(countries)}")
        return True
    
    except json.JSONDecodeError as e:
        print(f"✗ Config file is not valid JSON: {e}")
        return False
    except Exception as e:
        print(f"✗ Error reading config: {e}")
        return False

def main():
    """Main validation"""
    print("=" * 60)
    print("Immigration Automation - Project Validation")
    print("=" * 60)
    print()
    
    all_good = True
    
    # Check Python scripts
    print("Checking Python scripts...")
    all_good &= check_file_exists('scripts/immigration_scrapers.py', 'Immigration scrapers')
    all_good &= check_file_exists('scripts/rss_aggregator.py', 'RSS aggregator')
    all_good &= check_file_exists('scripts/fetch_immigration_updates.py', 'Fetch script')
    all_good &= check_file_exists('scripts/update_website_content.py', 'Content updater')
    all_good &= check_file_exists('scripts/deploy_to_hostinger.py', 'Deployment script')
    print()
    
    # Check configuration
    print("Checking configuration...")
    all_good &= validate_config()
    print()
    
    # Check GitHub Actions
    print("Checking GitHub Actions workflow...")
    all_good &= check_file_exists('.github/workflows/update-immigration-news.yml', 'GitHub Actions workflow')
    print()
    
    # Check documentation
    print("Checking documentation...")
    all_good &= check_file_exists('README.md', 'README')
    all_good &= check_file_exists('requirements.txt', 'Requirements file')
    print()
    
    # Check directories
    print("Checking directories...")
    for dir_name in ['config', 'scripts', '.github/workflows']:
        if Path(dir_name).exists():
            print(f"✓ Directory exists: {dir_name}")
        else:
            print(f"✗ Directory NOT FOUND: {dir_name}")
            all_good = False
    print()
    
    print("=" * 60)
    if all_good:
        print("✅ All validation checks passed!")
        print()
        print("Next steps:")
        print("1. Push this code to GitHub")
        print("2. Set up GitHub Secrets (FTP_HOST, FTP_USERNAME, FTP_PASSWORD)")
        print("3. Enable GitHub Actions")
        print("4. Trigger the workflow manually or wait for weekly run")
        return 0
    else:
        print("❌ Some validation checks failed!")
        print("Please review the errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
