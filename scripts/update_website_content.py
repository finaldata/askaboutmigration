#!/usr/bin/env python3
"""
Update website content with fetched immigration updates
"""
import json
import os
import sys
from pathlib import Path
from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class WebsiteContentUpdater:
    """Update website content with immigration updates"""
    
    def __init__(self, updates_path: str = None):
        if updates_path is None:
            updates_path = Path(__file__).parent.parent / 'data' / 'updates.json'
        
        self.updates_path = Path(updates_path)
        self.updates = self.load_updates()
    
    def load_updates(self) -> dict:
        """Load updates from JSON file"""
        if self.updates_path.exists():
            with open(self.updates_path, 'r') as f:
                return json.load(f)
        else:
            logger.error(f"Updates file not found: {self.updates_path}")
            return {'updates': []}
    
    def generate_html_cards(self) -> str:
        """Generate HTML cards for news updates"""
        updates = self.updates.get('updates', [])
        
        html_parts = []
        
        for update in updates:
            title = update.get('title', 'No title')
            url = update.get('url', '#')
            date = update.get('date', '')
            summary = update.get('summary', '')
            country = update.get('country', 'Unknown')
            source = update.get('source', 'Unknown')
            
            # Format date for display
            try:
                date_obj = datetime.strptime(date, '%Y-%m-%d')
                display_date = date_obj.strftime('%d/%m/%Y')
            except:
                display_date = date
            
            # Generate HTML card
            card_html = f'''
    <div class="news-card bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition duration-300">
      <div class="flex items-center justify-between mb-2">
        <span class="text-sm font-semibold text-blue-600">{country}</span>
        <span class="text-sm text-gray-500">{display_date}</span>
      </div>
      <h3 class="text-lg font-bold mb-2 text-gray-800 line-clamp-2">{title}</h3>
      <p class="text-gray-600 text-sm mb-4 line-clamp-3">{summary}</p>
      <div class="flex items-center justify-between">
        <span class="text-xs text-gray-500">Source: {source}</span>
        <a href="{url}" target="_blank" rel="noopener noreferrer" 
           class="text-blue-600 hover:text-blue-800 font-semibold text-sm transition duration-200">
          Read More →
        </a>
      </div>
    </div>
'''
            html_parts.append(card_html)
        
        return '\n'.join(html_parts)
    
    def generate_json_for_frontend(self) -> str:
        """Generate JSON formatted for frontend consumption"""
        updates = self.updates.get('updates', [])
        
        # Format for frontend
        frontend_data = {
            'updates': updates,
            'last_updated': self.updates.get('last_updated', datetime.now().isoformat()),
            'countries': {
                'New Zealand': [u for u in updates if u.get('country') == 'New Zealand'],
                'Australia': [u for u in updates if u.get('country') == 'Australia'],
                'Canada': [u for u in updates if u.get('country') == 'Canada'],
            }
        }
        
        return json.dumps(frontend_data, indent=2)
    
    def generate_html_page(self) -> str:
        """Generate complete HTML page section"""
        cards_html = self.generate_html_cards()
        
        html = f'''
<!-- Immigration News Updates Section -->
<section class="immigration-updates py-16 bg-gray-50">
  <div class="container mx-auto px-4">
    <div class="text-center mb-12">
      <h2 class="text-4xl font-bold text-gray-900 mb-4">Latest Immigration Updates</h2>
      <p class="text-gray-600 text-lg">Stay informed with the latest news and changes</p>
      <p class="text-sm text-gray-500 mt-2">Last updated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
    </div>
    
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{cards_html}
    </div>
  </div>
</section>
'''
        return html
    
    def save_outputs(self, output_dir: str = None):
        """Save all output formats"""
        if output_dir is None:
            output_dir = Path(__file__).parent.parent / 'output'
        else:
            output_dir = Path(output_dir)
        
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Save HTML cards only
        cards_path = output_dir / 'news_cards.html'
        with open(cards_path, 'w') as f:
            f.write(self.generate_html_cards())
        logger.info(f"✓ Saved HTML cards to {cards_path}")
        
        # Save complete HTML section
        section_path = output_dir / 'news_section.html'
        with open(section_path, 'w') as f:
            f.write(self.generate_html_page())
        logger.info(f"✓ Saved HTML section to {section_path}")
        
        # Save JSON for frontend
        json_path = output_dir / 'updates_frontend.json'
        with open(json_path, 'w') as f:
            f.write(self.generate_json_for_frontend())
        logger.info(f"✓ Saved frontend JSON to {json_path}")
        
        logger.info("=" * 60)
        logger.info("Content generation complete!")
        logger.info("=" * 60)


def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Update website content')
    parser.add_argument('--updates', help='Path to updates JSON file', default=None)
    parser.add_argument('--output', help='Output directory', default=None)
    parser.add_argument('--dry-run', action='store_true', help='Generate without saving')
    
    args = parser.parse_args()
    
    try:
        updater = WebsiteContentUpdater(args.updates)
        
        if args.dry_run:
            print("\n=== Sample HTML Output ===")
            print(updater.generate_html_page()[:500] + "...")
            print("\n✓ Dry run complete")
        else:
            updater.save_outputs(args.output)
            print(f"\n✓ Website content updated successfully")
        
        return 0
    
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        return 1


if __name__ == '__main__':
    sys.exit(main())
