# Immigration Website Automation

Automated system to monitor immigration websites from **New Zealand**, **Australia**, and **Canada** for updates, then automatically update your website at www.askaboutmigration.com.

## 🌟 Features

- **Multi-Source Monitoring**: Fetches from official government websites AND Google News RSS feeds
- **Smart Deduplication**: Prevents duplicate content
- **Automated Weekly Updates**: Runs every Monday via GitHub Actions
- **FTP Deployment**: Automatically deploys to Hostinger
- **Multiple Output Formats**: JSON data + HTML cards for easy integration
- **Caching System**: Remembers previous updates to avoid duplicates

## 📋 Quick Start

### Option 1: GitHub Actions (Recommended)

1. **Fork or push this repository to GitHub**

2. **Set up GitHub Secrets**:
   - Go to your repository → Settings → Secrets and variables → Actions
   - Add the following secrets:
     - `FTP_HOST`: Your Hostinger FTP host (e.g., `ftp.yourdomain.com`)
     - `FTP_USERNAME`: Your FTP username
     - `FTP_PASSWORD`: Your FTP password
     - `FTP_PORT`: FTP port (usually `21`)

3. **Enable GitHub Actions**:
   - Go to Actions tab → Enable workflows
   - The workflow will run automatically every Monday at 9 AM UTC
   - You can also trigger it manually from the Actions tab

4. **Done!** The automation will:
   - Fetch new immigration updates
   - Generate HTML/JSON content
   - Deploy to your Hostinger hosting

### Option 2: Local Testing

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Test fetching updates**:
   ```bash
   python scripts/fetch_immigration_updates.py --test
   ```

3. **Generate website content**:
   ```bash
   python scripts/update_website_content.py --dry-run
   ```

4. **Test FTP connection** (optional):
   ```bash
   export FTP_HOST="your-ftp-host"
   export FTP_USERNAME="your-username"
   export FTP_PASSWORD="your-password"
   
   python scripts/deploy_to_hostinger.py --test
   ```

## 📁 Project Structure

```
askaboutmigrationautomation/
├── .github/
│   └── workflows/
│       └── update-immigration-news.yml  # GitHub Actions workflow
├── config/
│   └── sources.json                     # Immigration sources configuration
├── scripts/
│   ├── immigration_scrapers.py          # Web scrapers for official sites
│   ├── rss_aggregator.py                # RSS feed aggregator
│   ├── fetch_immigration_updates.py     # Main fetching script
│   ├── update_website_content.py        # Content generator
│   └── deploy_to_hostinger.py           # FTP deployment
├── data/                                # Generated data (git-ignored)
│   ├── updates.json                     # Fetched updates
│   └── updates_cache.json               # Cache for deduplication
├── output/                              # Generated website content
│   ├── news_cards.html                  # Just the HTML cards
│   ├── news_section.html                # Complete section with wrapper
│   └── updates_frontend.json            # JSON for frontend
├── logs/
│   └── automation.log                   # Log files
└── requirements.txt                     # Python dependencies
```

## 🔧 Configuration

### Customizing Sources

Edit `config/sources.json` to:
- Enable/disable specific sources
- Add new RSS feeds
- Adjust selectors for web scraping
- Change max items per country

Example:
```json
{
  "sources": {
    "new_zealand": {
      "official_site": {
        "enabled": true,
        "url": "https://www.immigration.govt.nz/about-us/media-centre/news"
      },
      "rss_feeds": [
        {
          "enabled": true,
          "url": "https://news.google.com/rss/..."
        }
      ]
    }
  },
  "settings": {
    "max_items_per_country": 5
  }
}
```

### Customizing Schedule

Edit `.github/workflows/update-immigration-news.yml`:

```yaml
schedule:
  - cron: '0 9 * * 1'  # Every Monday at 9 AM UTC
```

Common schedules:
- `0 0 * * *` - Daily at midnight
- `0 */6 * * *` - Every 6 hours
- `0 9 * * 1,4` - Monday and Thursday at 9 AM

## 🚀 Deploying Updates

### Automated (GitHub Actions)
Updates deploy automatically when the workflow runs.

### Manual Deployment
```bash
# 1. Fetch updates
python scripts/fetch_immigration_updates.py

# 2. Generate content
python scripts/update_website_content.py

# 3. Deploy to Hostinger
python scripts/deploy_to_hostinger.py --output-dir output --remote-dir public_html/api
```

## 📊 Integrating with Your Website

The automation generates files in the `output/` directory (deployed to Hostinger):

### Option A: Using JSON (Recommended for dynamic sites)

```javascript
// Fetch the JSON data
fetch('/api/updates_frontend.json')
  .then(response => response.json())
  .then(data => {
    console.log('Latest updates:', data.updates);
    console.log('By country:', data.countries);
    // Render in your UI
  });
```

### Option B: Using HTML Cards

Include the pre-generated HTML:

```php
<?php include 'api/news_cards.html'; ?>
```

Or with JavaScript:
```javascript
fetch('/api/news_cards.html')
  .then(response => response.text())
  .then(html => {
    document.getElementById('news-container').innerHTML = html;
  });
```

## 🔍 Monitoring & Logs

- **GitHub Actions**: Check the Actions tab for workflow run history
- **Artifacts**: Each run uploads data files for 7 days (for debugging)
- **Logs**: Check `logs/automation.log` when running locally

## 🐛 Troubleshooting

### Updates not appearing?

1. Check GitHub Actions logs
2. Verify FTP credentials in GitHub Secrets
3. Ensure remote directory exists on Hostinger
4. Test locally: `python scripts/fetch_immigration_updates.py --test`

### FTP connection issues?

```bash
# Test connection
python scripts/deploy_to_hostinger.py --test

# Common fixes:
# - Try with --no-tls flag
# - Verify port (usually 21)
# - Check Hostinger firewall settings
```

### No new updates?

- Immigration sites may not have new content
- Check cache: `data/updates_cache.json`
- Try clearing cache and running again

### Scraping errors?

Government websites often change their HTML structure. Update selectors in `config/sources.json`.

## 📝 Development

### Adding a New Country

1. Add country to `config/sources.json`
2. Create scraper class in `scripts/immigration_scrapers.py`
3. Add to factory function `get_scraper()`
4. Test: `python scripts/fetch_immigration_updates.py --test`

### Custom Notifications

Add to workflow file (`.github/workflows/update-immigration-news.yml`):

```yaml
- name: Send Telegram notification
  if: success()
  run: |
    curl -X POST "https://api.telegram.org/bot${{ secrets.TELEGRAM_BOT_TOKEN }}/sendMessage" \
    -d chat_id=${{ secrets.TELEGRAM_CHAT_ID }} \
    -d text="✅ Immigration news updated!"
```

## 📄 License

MIT License - Feel free to use and modify for your project.

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review GitHub Actions logs
3. Test components individually using the CLI commands

---

**Last Updated**: January 2026  
**Automation Status**: ✅ Active
