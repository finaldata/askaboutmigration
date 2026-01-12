"""
Immigration website scrapers for New Zealand, Australia, and Canada
"""
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import logging
from typing import List, Dict, Optional
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BaseScraper:
    """Base class for immigration website scrapers"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.timeout = config.get('timeout_seconds', 30)
        self.user_agent = config.get('user_agent', 'Mozilla/5.0')
        self.headers = {
            'User-Agent': self.user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
        }
    
    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        """Fetch and parse a webpage"""
        try:
            logger.info(f"Fetching {url}")
            response = requests.get(url, headers=self.headers, timeout=self.timeout)
            response.raise_for_status()
            return BeautifulSoup(response.content, 'lxml')
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    def parse_date(self, date_str: str) -> Optional[str]:
        """Parse date string to standard format"""
        if not date_str:
            return None
        
        # Try common date formats
        formats = [
            '%d %B %Y',
            '%B %d, %Y',
            '%Y-%m-%d',
            '%d/%m/%Y',
            '%m/%d/%Y',
        ]
        
        for fmt in formats:
            try:
                date_obj = datetime.strptime(date_str.strip(), fmt)
                return date_obj.strftime('%Y-%m-%d')
            except ValueError:
                continue
        
        logger.warning(f"Could not parse date: {date_str}")
        return datetime.now().strftime('%Y-%m-%d')
    
    def scrape(self) -> List[Dict]:
        """Override this method in subclasses"""
        raise NotImplementedError


class NewZealandScraper(BaseScraper):
    """Scraper for New Zealand immigration website"""
    
    def scrape(self) -> List[Dict]:
        """Scrape New Zealand immigration news"""
        url = self.config.get('url', 'https://www.immigration.govt.nz/about-us/media-centre/news')
        soup = self.fetch_page(url)
        
        if not soup:
            return []
        
        articles = []
        selectors = self.config.get('selectors', {})
        
        # Find all article containers
        containers = soup.select(selectors.get('article_container', '.news-item'))
        
        for container in containers[:5]:  # Limit to 5 most recent
            try:
                title_elem = container.select_one(selectors.get('title', 'h3'))
                link_elem = container.select_one(selectors.get('link', 'a'))
                date_elem = container.select_one(selectors.get('date', '.date'))
                summary_elem = container.select_one(selectors.get('summary', 'p'))
                
                if title_elem and link_elem:
                    article_url = link_elem.get('href', '')
                    if article_url and not article_url.startswith('http'):
                        article_url = f"https://www.immigration.govt.nz{article_url}"
                    
                    articles.append({
                        'title': title_elem.get_text(strip=True),
                        'url': article_url,
                        'date': self.parse_date(date_elem.get_text(strip=True) if date_elem else ''),
                        'summary': summary_elem.get_text(strip=True)[:200] if summary_elem else '',
                        'country': 'New Zealand',
                        'source': 'immigration.govt.nz'
                    })
            except Exception as e:
                logger.error(f"Error parsing NZ article: {e}")
                continue
        
        logger.info(f"Scraped {len(articles)} articles from New Zealand")
        return articles


class AustraliaScraper(BaseScraper):
    """Scraper for Australia immigration website"""
    
    def scrape(self) -> List[Dict]:
        """Scrape Australian immigration news"""
        url = self.config.get('url', 'https://www.homeaffairs.gov.au/news-media/current-alerts')
        soup = self.fetch_page(url)
        
        if not soup:
            return []
        
        articles = []
        selectors = self.config.get('selectors', {})
        
        containers = soup.select(selectors.get('article_container', '.views-row'))
        
        for container in containers[:5]:
            try:
                title_elem = container.select_one(selectors.get('title', 'h3'))
                link_elem = container.select_one(selectors.get('link', 'a'))
                date_elem = container.select_one(selectors.get('date', '.date'))
                summary_elem = container.select_one(selectors.get('summary', 'p'))
                
                if title_elem and link_elem:
                    article_url = link_elem.get('href', '')
                    if article_url and not article_url.startswith('http'):
                        article_url = f"https://www.homeaffairs.gov.au{article_url}"
                    
                    articles.append({
                        'title': title_elem.get_text(strip=True),
                        'url': article_url,
                        'date': self.parse_date(date_elem.get_text(strip=True) if date_elem else ''),
                        'summary': summary_elem.get_text(strip=True)[:200] if summary_elem else '',
                        'country': 'Australia',
                        'source': 'homeaffairs.gov.au'
                    })
            except Exception as e:
                logger.error(f"Error parsing AU article: {e}")
                continue
        
        logger.info(f"Scraped {len(articles)} articles from Australia")
        return articles


class CanadaScraper(BaseScraper):
    """Scraper for Canada immigration website"""
    
    def scrape(self) -> List[Dict]:
        """Scrape Canadian immigration news"""
        url = self.config.get('url', 'https://www.canada.ca/en/immigration-refugees-citizenship/news.html')
        soup = self.fetch_page(url)
        
        if not soup:
            return []
        
        articles = []
        selectors = self.config.get('selectors', {})
        
        containers = soup.select(selectors.get('article_container', '.news-item'))
        
        for container in containers[:5]:
            try:
                title_elem = container.select_one(selectors.get('title', 'h3'))
                link_elem = container.select_one(selectors.get('link', 'a'))
                date_elem = container.select_one(selectors.get('date', 'time'))
                summary_elem = container.select_one(selectors.get('summary', 'p'))
                
                if title_elem and link_elem:
                    article_url = link_elem.get('href', '')
                    if article_url and not article_url.startswith('http'):
                        article_url = f"https://www.canada.ca{article_url}"
                    
                    articles.append({
                        'title': title_elem.get_text(strip=True),
                        'url': article_url,
                        'date': self.parse_date(date_elem.get('datetime', '') if date_elem else date_elem.get_text(strip=True) if date_elem else ''),
                        'summary': summary_elem.get_text(strip=True)[:200] if summary_elem else '',
                        'country': 'Canada',
                        'source': 'canada.ca'
                    })
            except Exception as e:
                logger.error(f"Error parsing CA article: {e}")
                continue
        
        logger.info(f"Scraped {len(articles)} articles from Canada")
        return articles


def get_scraper(country: str, config: Dict) -> Optional[BaseScraper]:
    """Factory function to get appropriate scraper"""
    scrapers = {
        'new_zealand': NewZealandScraper,
        'australia': AustraliaScraper,
        'canada': CanadaScraper,
    }
    
    scraper_class = scrapers.get(country.lower())
    if scraper_class:
        return scraper_class(config)
    return None
