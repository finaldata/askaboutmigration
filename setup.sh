#!/bin/bash
# Quick setup script for local development

set -e

echo "🚀 Immigration Automation Setup"
echo "================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"

# Create necessary directories
echo "Creating directories..."
mkdir -p data output logs
echo "✓ Directories created"

# Create sample environment file
if [ ! -f ".env.example" ]; then
    cat > .env.example << 'EOF'
# FTP Configuration for Hostinger
FTP_HOST=your-ftp-host.com
FTP_USERNAME=your-username
FTP_PASSWORD=your-password
FTP_PORT=21
EOF
    echo "✓ Created .env.example - Copy to .env and fill in your credentials"
fi

echo ""
echo "================================"
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Copy .env.example to .env and add your FTP credentials"
echo "2. Test fetching: python scripts/fetch_immigration_updates.py --test"
echo "3. Test content generation: python scripts/update_website_content.py --dry-run"
echo ""
echo "To activate the virtual environment:"
echo "  source venv/bin/activate"
echo ""
