"""
RSS feed aggregator for immigration news
"""
import feedparser
import logging
from datetime import datetime
from typing import List, Dict
import time
from dateutil import parser as date_parser

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RSSAggregator:
    """Aggregate news from RSS feeds"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.user_agent = config.get('user_agent', 'Mozilla/5.0')
    
    def parse_feed_date(self, date_str: str) -> str:
        """Parse RSS feed date to standard format"""
        try:
            dt = date_parser.parse(date_str)
            return dt.strftime('%Y-%m-%d')
        except Exception as e:
            logger.warning(f"Could not parse date {date_str}: {e}")
            return datetime.now().strftime('%Y-%m-%d')
    
    def fetch_rss_feed(self, feed_url: str, country: str) -> List[Dict]:
        """Fetch and parse RSS feed"""
        try:
            logger.info(f"Fetching RSS feed for {country}: {feed_url}")
            feed = feedparser.parse(feed_url)
            
            articles = []
            for entry in feed.entries[:5]:  # Limit to 5 most recent
                try:
                    # Get published date
                    pub_date = entry.get('published', entry.get('updated', ''))
                    
                    # Get summary/description
                    summary = entry.get('summary', entry.get('description', ''))
                    # Clean HTML tags from summary
                    from bs4 import BeautifulSoup
                    if summary:
                        summary = BeautifulSoup(summary, 'lxml').get_text(strip=True)[:200]
                    
                    articles.append({
                        'title': entry.get('title', 'No title'),
                        'url': entry.get('link', ''),
                        'date': self.parse_feed_date(pub_date) if pub_date else datetime.now().strftime('%Y-%m-%d'),
                        'summary': summary,
                        'country': country,
                        'source': 'Google News'
                    })
                except Exception as e:
                    logger.error(f"Error parsing RSS entry: {e}")
                    continue
            
            logger.info(f"Fetched {len(articles)} articles from {country} RSS feed")
            return articles
            
        except Exception as e:
            logger.error(f"Error fetching RSS feed {feed_url}: {e}")
            return []
    
    def aggregate_all_feeds(self, sources: Dict) -> List[Dict]:
        """Aggregate all RSS feeds from config"""
        all_articles = []
        
        for country_key, country_data in sources.items():
            rss_feeds = country_data.get('rss_feeds', [])
            country_name = country_key.replace('_', ' ').title()
            
            for feed_config in rss_feeds:
                if feed_config.get('enabled', True):
                    feed_url = feed_config.get('url')
                    feed_country = feed_config.get('country', country_name)
                    
                    if feed_url:
                        articles = self.fetch_rss_feed(feed_url, feed_country)
                        all_articles.extend(articles)
                        
                        # Be polite with delays
                        time.sleep(1)
        
        logger.info(f"Total RSS articles aggregated: {len(all_articles)}")
        return all_articles
