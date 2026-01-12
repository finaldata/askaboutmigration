# How to Upload to GitHub - Step-by-Step Guide

## 📋 Prerequisites Check

First, let's verify what you have:

```bash
# Check if git is installed
git --version

# Check if you have any files to upload
ls -la /home/emcielo/OtherProjects/askaboutmigrationautomation/
```

---

## Method 1: Using Git Commands (Recommended)

### Step 1: Create a GitHub Account (if you don't have one)

1. Go to https://github.com
2. Click **Sign up**
3. Follow the registration process
4. Verify your email address

### Step 2: Create a New Repository on GitHub

1. Log in to GitHub
2. Click the **+** icon in the top-right corner
3. Select **New repository**
4. Fill in the details:
   - **Repository name**: `askaboutmigrationautomation` (or any name you prefer)
   - **Description**: "Automated immigration news monitoring for www.askaboutmigration.com"
   - **Visibility**: 
     - Choose **Public** (for unlimited free GitHub Actions)
     - Or **Private** (2,000 free minutes/month)
   - ❌ **Do NOT check** "Add a README file"
   - ❌ **Do NOT check** "Add .gitignore"
   - ❌ **Do NOT check** "Choose a license"
5. Click **Create repository**

### Step 3: Configure Git (First-Time Setup)

If this is your first time using Git, configure your identity:

```bash
# Set your name
git config --global user.name "Your Name"

# Set your email (use the same email as your GitHub account)
git config --global user.email "your.email@example.com"

# Verify settings
git config --list
```

### Step 4: Initialize Local Repository

```bash
# Navigate to your project directory
cd /home/emcielo/OtherProjects/askaboutmigrationautomation

# Initialize git repository
git init

# Add all files to staging
git add .

# Check what will be committed
git status

# Create your first commit
git commit -m "Initial commit: Immigration automation system"
```

### Step 5: Connect to GitHub and Push

After creating the repository on GitHub, you'll see a page with instructions. Copy the repository URL.

```bash
# Add your GitHub repository as remote
# Replace YOUR_USERNAME with your actual GitHub username
git remote add origin https://github.com/YOUR_USERNAME/askaboutmigrationautomation.git

# Verify remote was added
git remote -v

# Rename branch to main (if needed)
git branch -M main

# Push your code to GitHub
git push -u origin main
```

### Step 6: Authenticate

When you run `git push`, you'll be asked to authenticate:

**Option A: Personal Access Token (Recommended)**
1. Go to GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click **Generate new token** → **Generate new token (classic)**
3. Give it a name: "Immigration Automation"
4. Select scopes: ✅ **repo** (check all repo permissions)
5. Click **Generate token**
6. **COPY THE TOKEN** (you won't see it again!)
7. When prompted for password, use the token instead

**Option B: GitHub CLI**
```bash
# Install GitHub CLI (if not installed)
# Then authenticate
gh auth login
```

---

## Method 2: Using GitHub Web Interface (Easier for Beginners)

### Step 1: Create Repository (same as Method 1, Step 2)

### Step 2: Upload Files via Web Interface

1. On your new repository page, click **uploading an existing file**
2. **Drag and drop** all your files from:
   `/home/emcielo/OtherProjects/askaboutmigrationautomation/`
   
   Or click **choose your files** and select all files

3. **Important**: You need to upload the folder structure too:
   - Upload files in root first
   - Then create folders by clicking **Create new file**
   - Type: `scripts/.gitkeep` (this creates the scripts folder)
   - Upload scripts files into that folder
   - Repeat for `config/`, `.github/workflows/`, `examples/`

4. After uploading, scroll down and click **Commit changes**

### Step 3: Enable GitHub Actions

1. Go to **Settings** tab
2. Click **Actions** → **General**
3. Under "Actions permissions", select **Allow all actions and reusable workflows**
4. Click **Save**

---

## Quick Check - What to Upload

Make sure these files are uploaded:

```
✅ .gitignore
✅ README.md
✅ SETUP_GUIDE.md
✅ requirements.txt
✅ setup.sh
✅ quickstart.sh
✅ validate.py
✅ config/sources.json
✅ scripts/immigration_scrapers.py
✅ scripts/rss_aggregator.py
✅ scripts/fetch_immigration_updates.py
✅ scripts/update_website_content.py
✅ scripts/deploy_to_hostinger.py
✅ .github/workflows/update-immigration-news.yml
✅ examples/integration-example.html
```

**Do NOT upload** (these are auto-ignored by .gitignore):
- ❌ data/ folder
- ❌ output/ folder
- ❌ logs/ folder
- ❌ __pycache__/
- ❌ .env files

---

## After Uploading - Next Steps

### 1. Verify Files on GitHub

Visit: `https://github.com/YOUR_USERNAME/askaboutmigrationautomation`

You should see all your files!

### 2. Configure GitHub Secrets

1. Go to your repository on GitHub
2. Click **Settings** tab
3. Click **Secrets and variables** → **Actions**
4. Click **New repository secret**
5. Add these secrets one by one:

| Secret Name | Value | Where to get it |
|------------|-------|-----------------|
| **FTP_HOST** | Your FTP hostname | Hostinger hPanel → Files → FTP Accounts |
| **FTP_USERNAME** | Your FTP username | Hostinger hPanel → Files → FTP Accounts |
| **FTP_PASSWORD** | Your FTP password | Hostinger hPanel → Files → FTP Accounts |
| **FTP_PORT** | `21` | Usually 21 (standard FTP port) |

**To add each secret:**
- Click **New repository secret**
- Enter **Name** (e.g., `FTP_HOST`)
- Enter **Secret** (e.g., `ftp.yourdomain.com`)
- Click **Add secret**

### 3. Enable GitHub Actions

1. Go to **Actions** tab
2. If you see a message about workflows, click **I understand my workflows, go ahead and enable them**
3. You should now see: **Update Immigration News** workflow

### 4. Run Your First Test

1. In the **Actions** tab
2. Click **Update Immigration News** (left sidebar)
3. Click **Run workflow** (right side)
4. Click the green **Run workflow** button
5. Watch it run! ⏱️ Takes about 2-5 minutes

### 5. Check the Results

After the workflow completes:
- ✅ Green checkmark = Success!
- ❌ Red X = Failed (click to see error logs)

If successful, your files are now on Hostinger at:
- `public_html/api/updates_frontend.json`
- `public_html/api/news_cards.html`
- `public_html/api/news_section.html`

---

## Troubleshooting

### "Permission denied" when pushing

```bash
# Use HTTPS instead of SSH
git remote set-url origin https://github.com/YOUR_USERNAME/askaboutmigrationautomation.git

# Then push again
git push -u origin main
```

### "Repository not found"

- Double-check the repository name
- Make sure you're using YOUR username, not a placeholder
- Verify the repository exists on GitHub

### Authentication failed

- Use a Personal Access Token instead of password
- Or use GitHub CLI: `gh auth login`

### Files not showing up

```bash
# Check what git is tracking
git status

# Make sure files are added
git add .

# Commit and push again
git commit -m "Add all files"
git push
```

---

## 🎉 Success Checklist

After uploading, verify:

- [ ] Repository created on GitHub
- [ ] All files visible in repository
- [ ] .github/workflows/update-immigration-news.yml exists
- [ ] GitHub Actions enabled
- [ ] Secrets configured (FTP_HOST, FTP_USERNAME, FTP_PASSWORD)
- [ ] First workflow run successful
- [ ] Files deployed to Hostinger

---

## Need Help?

If you get stuck, you can:
1. Check the error messages carefully
2. Search the error on Google
3. Ask me for help with specific error messages

**Common first-time Git commands reference:**

```bash
git status          # See what's changed
git add .           # Add all files
git commit -m "msg" # Save changes with message
git push            # Upload to GitHub
git pull            # Download from GitHub
git log             # See history
```
