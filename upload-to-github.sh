#!/bin/bash
# Automated GitHub upload script

echo "╔══════════════════════════════════════════════════════════╗"
echo "║         Upload to GitHub - Interactive Setup            ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first."
    exit 1
fi

echo "✓ Git is installed: $(git --version)"
echo ""

# Get GitHub username
echo "📝 Step 1: GitHub Repository Information"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
read -p "Enter your GitHub username: " github_username

if [ -z "$github_username" ]; then
    echo "❌ Username cannot be empty"
    exit 1
fi

read -p "Enter repository name (default: askaboutmigrationautomation): " repo_name
repo_name=${repo_name:-askaboutmigrationautomation}

echo ""
echo "Repository URL will be: https://github.com/$github_username/$repo_name"
read -p "Is this correct? (y/n): " confirm

if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
    echo "❌ Cancelled"
    exit 1
fi

echo ""
echo "📝 Step 2: Git Configuration"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check if git is already configured
current_name=$(git config --global user.name 2>/dev/null)
current_email=$(git config --global user.email 2>/dev/null)

if [ -n "$current_name" ] && [ -n "$current_email" ]; then
    echo "✓ Git is already configured:"
    echo "  Name: $current_name"
    echo "  Email: $current_email"
    read -p "Keep these settings? (y/n): " keep_config
    
    if [ "$keep_config" != "y" ] && [ "$keep_config" != "Y" ]; then
        read -p "Enter your name: " user_name
        read -p "Enter your email: " user_email
        git config --global user.name "$user_name"
        git config --global user.email "$user_email"
        echo "✓ Git configured"
    fi
else
    read -p "Enter your name: " user_name
    read -p "Enter your email (same as GitHub): " user_email
    git config --global user.name "$user_name"
    git config --global user.email "$user_email"
    echo "✓ Git configured"
fi

echo ""
echo "📦 Step 3: Initializing Repository"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    git init
    echo "✓ Git repository initialized"
else
    echo "✓ Git repository already exists"
fi

# Add all files
git add .
echo "✓ Files added to staging"

# Check status
echo ""
echo "Files to be committed:"
git status --short

echo ""
read -p "Proceed with commit? (y/n): " proceed_commit

if [ "$proceed_commit" != "y" ] && [ "$proceed_commit" != "Y" ]; then
    echo "❌ Cancelled"
    exit 1
fi

# Commit
git commit -m "Initial commit: Immigration automation system" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓ Changes committed"
else
    echo "⚠ No changes to commit or already committed"
fi

# Set branch to main
git branch -M main 2>/dev/null
echo "✓ Branch set to 'main'"

echo ""
echo "📝 Step 4: Connecting to GitHub"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Check if remote already exists
if git remote | grep -q "origin"; then
    echo "⚠ Remote 'origin' already exists"
    current_remote=$(git remote get-url origin)
    echo "Current remote: $current_remote"
    read -p "Update remote URL? (y/n): " update_remote
    
    if [ "$update_remote" = "y" ] || [ "$update_remote" = "Y" ]; then
        git remote set-url origin "https://github.com/$github_username/$repo_name.git"
        echo "✓ Remote URL updated"
    fi
else
    git remote add origin "https://github.com/$github_username/$repo_name.git"
    echo "✓ Remote added"
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "⚠️  IMPORTANT: Create the repository on GitHub first!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Before pushing, make sure you have:"
echo "1. Created a NEW repository on GitHub named: $repo_name"
echo "2. Do NOT initialize it with README, .gitignore, or license"
echo "3. Keep the repository page open in your browser"
echo ""
echo "To create the repository:"
echo "1. Go to: https://github.com/new"
echo "2. Repository name: $repo_name"
echo "3. Choose Public (for free unlimited Actions) or Private"
echo "4. Click 'Create repository'"
echo ""

read -p "Have you created the repository on GitHub? (y/n): " repo_created

if [ "$repo_created" != "y" ] && [ "$repo_created" != "Y" ]; then
    echo ""
    echo "⏸️  Setup paused. After creating repository on GitHub, run:"
    echo "   git push -u origin main"
    echo ""
    exit 0
fi

echo ""
echo "📤 Step 5: Pushing to GitHub"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "You will be prompted for authentication."
echo ""
echo "⚠️  IMPORTANT: Use a Personal Access Token, not your password!"
echo ""
echo "If you don't have a token:"
echo "1. Go to: https://github.com/settings/tokens"
echo "2. Click: Generate new token → Generate new token (classic)"
echo "3. Name it: Immigration Automation"
echo "4. Select scope: ✅ repo (all repo permissions)"
echo "5. Generate and COPY the token"
echo "6. Use the token as your password when prompted"
echo ""

read -p "Ready to push? (y/n): " ready_push

if [ "$ready_push" != "y" ] && [ "$ready_push" != "Y" ]; then
    echo ""
    echo "⏸️  When ready, run: git push -u origin main"
    exit 0
fi

echo ""
echo "Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "🎉 SUCCESS! Files uploaded to GitHub!"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "✓ Repository: https://github.com/$github_username/$repo_name"
    echo ""
    echo "📋 Next Steps:"
    echo ""
    echo "1. Configure GitHub Secrets (REQUIRED):"
    echo "   → Go to: https://github.com/$github_username/$repo_name/settings/secrets/actions"
    echo "   → Add these secrets:"
    echo "      • FTP_HOST (your Hostinger FTP hostname)"
    echo "      • FTP_USERNAME (your FTP username)"
    echo "      • FTP_PASSWORD (your FTP password)"
    echo ""
    echo "2. Enable GitHub Actions:"
    echo "   → Go to: https://github.com/$github_username/$repo_name/actions"
    echo "   → Click 'I understand my workflows, go ahead and enable them'"
    echo ""
    echo "3. Run your first update:"
    echo "   → Go to Actions tab"
    echo "   → Click 'Update Immigration News'"
    echo "   → Click 'Run workflow'"
    echo ""
    echo "📖 Full guide: See SETUP_GUIDE.md"
    echo ""
else
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "❌ Push failed"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "Common issues:"
    echo "1. Repository doesn't exist on GitHub - Create it first"
    echo "2. Authentication failed - Use Personal Access Token"
    echo "3. Wrong repository name - Check spelling"
    echo ""
    echo "To retry manually:"
    echo "  git push -u origin main"
    echo ""
fi
