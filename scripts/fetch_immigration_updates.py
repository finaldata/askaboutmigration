#!/usr/bin/env python3
"""
Main script to fetch immigration updates from all sources
"""
import json
import os
import sys
from pathlib import Path
from datetime import datetime
import logging
from typing import List, Dict

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent))

from immigration_scrapers import get_scraper
from rss_aggregator import RSSAggregator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ImmigrationUpdateFetcher:
    """Main class to fetch all immigration updates"""
    
    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = Path(__file__).parent.parent / 'config' / 'sources.json'
        
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.sources = self.config.get('sources', {})
        self.settings = self.config.get('settings', {})
        self.max_items = self.settings.get('max_items_per_country', 5)
    
    def load_cache(self, cache_path: Path) -> Dict:
        """Load existing cache to avoid duplicates"""
        if cache_path.exists():
            try:
                with open(cache_path, 'r') as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Could not load cache: {e}")
        return {'updates': [], 'last_updated': None}
    
    def save_cache(self, cache_path: Path, data: Dict):
        """Save cache"""
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        with open(cache_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def is_duplicate(self, article: Dict, cached_articles: List[Dict]) -> bool:
        """Check if article already exists in cache"""
        for cached in cached_articles:
            if (cached.get('title') == article.get('title') and 
                cached.get('url') == article.get('url')):
                return True
        return False
    
    def fetch_all_updates(self) -> List[Dict]:
        """Fetch updates from all sources"""
        all_updates = []
        
        # 1. Fetch from official government sites
        logger.info("=" * 60)
        logger.info("Fetching from official government websites...")
        logger.info("=" * 60)
        
        for country_key, country_data in self.sources.items():
            official_site = country_data.get('official_site', {})
            
            if official_site.get('enabled', True):
                scraper = get_scraper(country_key, official_site)
                if scraper:
                    try:
                        articles = scraper.scrape()
                        all_updates.extend(articles)
                    except Exception as e:
                        logger.error(f"Error scraping {country_key}: {e}")
        
        # 2. Fetch from RSS feeds
        logger.info("=" * 60)
        logger.info("Fetching from RSS feeds...")
        logger.info("=" * 60)
        
        rss_aggregator = RSSAggregator(self.settings)
        rss_articles = rss_aggregator.aggregate_all_feeds(self.sources)
        all_updates.extend(rss_articles)
        
        logger.info("=" * 60)
        logger.info(f"Total updates fetched: {len(all_updates)}")
        logger.info("=" * 60)
        
        return all_updates
    
    def deduplicate_and_sort(self, updates: List[Dict]) -> List[Dict]:
        """Remove duplicates and sort by date"""
        # Remove duplicates based on title and URL
        seen = set()
        unique_updates = []
        
        for update in updates:
            key = (update.get('title', ''), update.get('url', ''))
            if key not in seen and update.get('title'):
                seen.add(key)
                unique_updates.append(update)
        
        # Sort by date (most recent first)
        unique_updates.sort(
            key=lambda x: x.get('date', '2000-01-01'),
            reverse=True
        )
        
        logger.info(f"After deduplication: {len(unique_updates)} unique updates")
        return unique_updates
    
    def limit_per_country(self, updates: List[Dict]) -> List[Dict]:
        """Limit number of updates per country"""
        country_counts = {}
        filtered_updates = []
        
        for update in updates:
            country = update.get('country', 'Unknown')
            count = country_counts.get(country, 0)
            
            if count < self.max_items:
                filtered_updates.append(update)
                country_counts[country] = count + 1
        
        logger.info(f"After limiting per country: {len(filtered_updates)} updates")
        for country, count in country_counts.items():
            logger.info(f"  {country}: {count} updates")
        
        return filtered_updates
    
    def run(self, output_path: str = None, cache_path: str = None) -> Dict:
        """Main execution method"""
        if output_path is None:
            output_path = Path(__file__).parent.parent / 'data' / 'updates.json'
        else:
            output_path = Path(output_path)
        
        if cache_path is None:
            cache_path = Path(__file__).parent.parent / 'data' / 'updates_cache.json'
        else:
            cache_path = Path(cache_path)
        
        # Load cache
        cache_data = self.load_cache(cache_path)
        cached_updates = cache_data.get('updates', [])
        
        # Fetch new updates
        new_updates = self.fetch_all_updates()
        
        # Combine with cache and deduplicate
        all_updates = cached_updates + new_updates
        unique_updates = self.deduplicate_and_sort(all_updates)
        
        # Limit per country
        limited_updates = self.limit_per_country(unique_updates)
        
        # Prepare output
        output_data = {
            'updates': limited_updates,
            'last_updated': datetime.now().isoformat(),
            'total_count': len(limited_updates)
        }
        
        # Save to output file
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            json.dump(output_data, f, indent=2)
        
        # Save cache (keep more items in cache for deduplication)
        cache_data = {
            'updates': unique_updates[:50],  # Keep last 50 for deduplication
            'last_updated': datetime.now().isoformat()
        }
        self.save_cache(cache_path, cache_data)
        
        logger.info("=" * 60)
        logger.info(f"✓ Saved {len(limited_updates)} updates to {output_path}")
        logger.info(f"✓ Updated cache at {cache_path}")
        logger.info("=" * 60)
        
        return output_data


def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Fetch immigration updates')
    parser.add_argument('--config', help='Path to config file', default=None)
    parser.add_argument('--output', help='Output file path', default=None)
    parser.add_argument('--cache', help='Cache file path', default=None)
    parser.add_argument('--test', action='store_true', help='Run in test mode')
    
    args = parser.parse_args()
    
    try:
        fetcher = ImmigrationUpdateFetcher(args.config)
        result = fetcher.run(args.output, args.cache)
        
        if args.test:
            print("\nSample updates:")
            print(json.dumps(result['updates'][:3], indent=2))
        
        print(f"\n✓ Successfully fetched {result['total_count']} immigration updates")
        return 0
    
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
