# Immigration Automation - Setup Guide

## 📋 Prerequisites

Before you begin, make sure you have:

- ✅ GitHub account
- ✅ Hostinger hosting with FTP access
- ✅ FTP credentials (host, username, password)

## 🚀 Setup Instructions

### Step 1: Push Code to GitHub

```bash
# Initialize git repository (if not already done)
cd /home/emcielo/OtherProjects/askaboutmigrationautomation
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Immigration automation system"

# Create repository on GitHub (via web interface)
# Then add remote and push
git remote add origin https://github.com/YOUR_USERNAME/askaboutmigrationautomation.git
git branch -M main
git push -u origin main
```

### Step 2: Configure GitHub Secrets

1. Go to your GitHub repository
2. Click **Settings** → **Secrets and variables** → **Actions**
3. Click **New repository secret** and add the following:

| Secret Name | Value | Example |
|------------|-------|---------|
| `FTP_HOST` | Your Hostinger FTP hostname | `ftp.yourdomain.com` or `your-server.hostinger.com` |
| `FTP_USERNAME` | Your FTP username | `u123456789` or `username@yourdomain.com` |
| `FTP_PASSWORD` | Your FTP password | `your-secure-password` |
| `FTP_PORT` | FTP port (optional, default 21) | `21` |

**Finding your Hostinger FTP credentials:**
- Log in to Hostinger control panel (hPanel)
- Go to **Files** → **FTP Accounts**
- Find or create FTP account credentials

### Step 3: Enable GitHub Actions

1. Go to the **Actions** tab in your repository
2. Click **I understand my workflows, go ahead and enable them**
3. You should see the workflow **"Update Immigration News"**

### Step 4: Test the Workflow

**Option A: Manual Trigger (Recommended for first run)**

1. Go to **Actions** tab
2. Click **Update Immigration News** workflow
3. Click **Run workflow** → **Run workflow**
4. Watch the progress in real-time

**Option B: Wait for Scheduled Run**

The workflow automatically runs every Monday at 9 AM UTC.

### Step 5: Integrate with Your Website

The automation deploys files to `public_html/api/` on your Hostinger hosting.

#### Option A: Dynamic Integration (Recommended)

Add this to your website (where you want the news to appear):

```html
<div id="immigration-news-container" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
  <p>Loading latest immigration updates...</p>
</div>

<script>
fetch('/api/updates_frontend.json')
  .then(response => response.json())
  .then(data => {
    const container = document.getElementById('immigration-news-container');
    
    // Clear loading message
    container.innerHTML = '';
    
    // Render news cards
    data.updates.forEach(update => {
      const card = document.createElement('div');
      card.className = 'news-card bg-white rounded-lg shadow-md p-6';
      card.innerHTML = `
        <div class="flex items-center justify-between mb-2">
          <span class="text-sm font-semibold text-blue-600">${update.country}</span>
          <span class="text-sm text-gray-500">${update.date}</span>
        </div>
        <h3 class="text-lg font-bold mb-2">${update.title}</h3>
        <p class="text-gray-600 text-sm mb-4">${update.summary}</p>
        <a href="${update.url}" target="_blank" class="text-blue-600 hover:text-blue-800 font-semibold">
          Read More →
        </a>
      `;
      container.appendChild(card);
    });
  })
  .catch(error => {
    console.error('Error loading updates:', error);
    document.getElementById('immigration-news-container').innerHTML = 
      '<p>Unable to load updates at this time.</p>';
  });
</script>
```

#### Option B: Server-Side Include (PHP)

```php
<?php
// In your PHP file where you want news to appear
$news_html = file_get_contents($_SERVER['DOCUMENT_ROOT'] . '/api/news_cards.html');
echo $news_html;
?>
```

#### Option C: Simple HTML Include

```html
<!-- Just include the pre-generated HTML -->
<iframe src="/api/news_section.html" width="100%" frameborder="0"></iframe>
```

## 🔧 Customization

### Change Update Frequency

Edit `.github/workflows/update-immigration-news.yml`:

```yaml
schedule:
  - cron: '0 9 * * 1'  # Current: Every Monday at 9 AM
  # Change to:
  - cron: '0 0 * * *'  # Daily at midnight
  # Or:
  - cron: '0 */12 * * *'  # Every 12 hours
```

### Customize Remote Directory

By default, files deploy to `public_html/api/`. To change:

Edit `.github/workflows/update-immigration-news.yml`:

```yaml
- name: Deploy to Hostinger
  run: |
    python scripts/deploy_to_hostinger.py --remote-dir public_html/data
```

### Add More Countries

1. Edit `config/sources.json`
2. Add new country configuration
3. Create scraper in `scripts/immigration_scrapers.py`
4. Test locally before pushing

### Adjust Items Per Country

Edit `config/sources.json`:

```json
{
  "settings": {
    "max_items_per_country": 10  // Change from 5 to 10
  }
}
```

## 🐛 Troubleshooting

### Workflow Fails

**Check the logs:**
1. Go to **Actions** tab
2. Click on the failed workflow run
3. Expand the failed step to see error details

**Common issues:**

- **FTP connection failed**: Double-check your FTP credentials in GitHub Secrets
- **Permission denied**: Ensure FTP user has write permissions to `public_html`
- **Scraping errors**: Website structures may have changed, update selectors in `config/sources.json`

### No New Updates

- Immigration websites may not have new content
- Check if cache needs clearing (in GitHub Actions artifacts)
- Verify RSS feeds are still active

### Testing Locally

If you want to test locally before using GitHub Actions:

```bash
# 1. Install dependencies (requires pip)
pip3 install -r requirements.txt

# 2. Test fetching
python3 scripts/fetch_immigration_updates.py --test

# 3. Test content generation
python3 scripts/update_website_content.py --dry-run

# 4. Test FTP (with credentials)
export FTP_HOST="your-host"
export FTP_USERNAME="your-username"
export FTP_PASSWORD="your-password"
python3 scripts/deploy_to_hostinger.py --test
```

## 📊 Monitoring

### View Workflow History

- **Actions** tab shows all past runs
- Green ✓ = Success
- Red ✗ = Failed

### Download Generated Files

Each workflow run creates an artifact:
1. Go to completed workflow run
2. Scroll to **Artifacts** section
3. Download **immigration-updates** (available for 7 days)

## 🔒 Security Best Practices

✅ **DO:**
- Keep FTP credentials in GitHub Secrets only
- Use FTP_TLS (enabled by default in scripts)
- Regularly update dependencies

❌ **DON'T:**
- Commit FTP credentials to repository
- Share GitHub repository with sensitive secrets
- Use same password for multiple services

## 📅 Maintenance

**Monthly:**
- Check workflow runs are successful
- Verify website is displaying updates correctly

**Quarterly:**
- Update Python dependencies
- Check if immigration website structures changed
- Review and update scrapers if needed

**As Needed:**
- Adjust update frequency based on your needs
- Add/remove news sources
- Customize output formatting

## 🎉 Success Checklist

- [ ] Code pushed to GitHub
- [ ] GitHub Secrets configured
- [ ] GitHub Actions enabled
- [ ] First workflow run successful
- [ ] Files deployed to Hostinger
- [ ] Website displays immigration updates
- [ ] Weekly updates working automatically

---

Need help? Check the main [README.md](README.md) or review the workflow logs in GitHub Actions.
