"""
Electric Shuffle scraper (NYC and London) using Playwright
"""
from datetime import datetime
from bs4 import BeautifulSoup
from scrapers.base_scraper import BaseScraper
import logging

logger = logging.getLogger(__name__)


def scrape_electric_shuffle(guests, target_date):
    """Electric Shuffle NYC scraper function"""
    results = []
    
    try:
        url = f"https://www.sevenrooms.com/explore/electricshufflenyc/reservations/create/search/?date={str(target_date)}&halo=120&party_size={str(guests)}&start_time=ALL"
        
        with BaseScraper() as scraper:
            scraper.goto(url, timeout=60000, wait_until="networkidle")
            scraper.wait_for_timeout(8000)  # Wait for page to fully render
            
            try:
                scraper.wait_for_selector('span[data-test="reservation-timeslot-button-description"]', timeout=45000)
                scraper.wait_for_timeout(3000)  # Additional wait for slots to be fully loaded
            except Exception:
                logger.info('No slots available on Electric Shuffle NYC or page took too long to load')
                return results
            
            content = scraper.get_content()
            soup = BeautifulSoup(content, "html.parser")
            slots = soup.find_all('div', {'class': 'sc-imWYAI cTOWnZ'})
            
            if len(slots) == 0:
                logger.info('No slots available on Electric Shuffle NYC')
                return results
            
            logger.info(f'Found {len(slots)} available slots on Electric Shuffle NYC')
            
            for slot in slots:
                status = "Available"
                
                try:
                    time = slot.find('div').get_text().strip()
                except:
                    time = "None"
                
                try:
                    length = slot.get_text().strip()
                except:
                    length = "None"
                
                slot_data = {
                    'date': target_date,
                    'time': time,
                    'price': length,
                    'status': status,
                    'timestamp': datetime.now().isoformat(),
                    'website': 'Electric Shuffle (NYC)'
                }
                results.append(slot_data)
        
        return results
        
    except Exception as e:
        logger.error(f"Error scraping Electric Shuffle NYC: {e}", exc_info=True)
        raise e


def scrape_electric_shuffle_london(guests, target_date):
    """Electric Shuffle London scraper function"""
    results = []
    
    try:
        url = (
            "https://electricshuffle.com/uk/london/book/shuffleboard?"
            f"preferedvenue=7&preferedtime=23%3A00&guestQuantity={guests}&date={target_date}"
        )
        
        with BaseScraper() as scraper:
            scraper.goto(url, timeout=60000, wait_until="networkidle")
            scraper.wait_for_timeout(8000)  # Wait for page to fully render
            
            # Wait for time slots container to appear
            try:
                scraper.wait_for_selector('button.time-slot, div.slot, [class*="time-slot"], [class*="slot"]', timeout=45000)
                scraper.wait_for_timeout(3000)  # Additional wait for slots to be fully loaded
            except Exception:
                logger.warning("Time slot elements not found, continuing anyway...")
            
            content = scraper.get_content()
            soup = BeautifulSoup(content, "html.parser")
            
            # Find available time slots
            # This selector may need adjustment based on actual page structure
            slots = soup.find_all('button', {'class': 'time-slot'}) or soup.find_all('div', {'class': 'slot'})
            
            for slot in slots:
                try:
                    time = slot.get_text().strip()
                except:
                    time = "None"
                
                slot_data = {
                    'date': target_date,
                    'time': time,
                    'price': 'N/A',
                    'status': 'Available',
                    'timestamp': datetime.now().isoformat(),
                    'website': 'Electric Shuffle (London)'
                }
                results.append(slot_data)
        
        return results
        
    except Exception as e:
        logger.error(f"Error scraping Electric Shuffle London: {e}", exc_info=True)
        raise e

