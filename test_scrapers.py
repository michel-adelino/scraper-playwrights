"""
Test script to run all scrapers once for verification in the backend project
"""
import sys
import os
from datetime import datetime, timedelta

# Add the backend directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from scrapers import swingers, electric_shuffle, lawn_club, spin, five_iron_golf, lucky_strike, easybowl
from scrapers import fair_game, clays_bar, puttshack, flight_club_darts, f1_arcade

# Test configuration
TEST_GUESTS = 6
TEST_DATE = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")  # 7 days from now

def test_scraper(scraper_func, name, *args, **kwargs):
    """Test a single scraper function"""
    print(f"\n{'='*60}")
    print(f"Testing: {name}")
    print(f"Date: {TEST_DATE}, Guests: {TEST_GUESTS}")
    print(f"{'='*60}")
    
    try:
        results = scraper_func(*args, **kwargs)
        if results:
            print(f"✓ SUCCESS: Found {len(results)} slots")
            # Show first 3 results as sample
            for i, slot in enumerate(results[:3], 1):
                print(f"  Sample {i}: {slot.get('time', 'N/A')} - {slot.get('status', 'N/A')} - {slot.get('price', 'N/A')}")
            if len(results) > 3:
                print(f"  ... and {len(results) - 3} more slots")
        else:
            print(f"⚠ WARNING: No slots found (this might be normal if no availability)")
        return True, len(results)
    except Exception as e:
        print(f"✗ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False, 0

def test_all_scrapers():
    """Test all scrapers in sequence"""
    print(f"\n{'#'*60}")
    print(f"TESTING ALL SCRAPERS (Playwright-based)")
    print(f"Test Date: {TEST_DATE}")
    print(f"Test Guests: {TEST_GUESTS}")
    print(f"{'#'*60}\n")
    
    results_summary = []
    
    # NYC Scrapers
    print("\n" + "="*60)
    print("NYC SCRAPERS")
    print("="*60)
    
    test_cases = [
        # (scraper_func, name, *args, **kwargs)
        (swingers.scrape_swingers, "Swingers NYC", TEST_GUESTS, TEST_DATE),
        (electric_shuffle.scrape_electric_shuffle, "Electric Shuffle NYC", TEST_GUESTS, TEST_DATE),
        (lawn_club.scrape_lawn_club, "Lawn Club NYC (Indoor Gaming)", TEST_GUESTS, TEST_DATE, 'indoor_gaming'),
        (lawn_club.scrape_lawn_club, "Lawn Club NYC (Curling Lawns)", TEST_GUESTS, TEST_DATE, 'curling_lawns'),
        (spin.scrape_spin, "SPIN NYC", TEST_GUESTS, TEST_DATE),
        (five_iron_golf.scrape_five_iron_golf, "Five Iron Golf NYC (FiDi)", TEST_GUESTS, TEST_DATE, 'fidi'),
        (lucky_strike.scrape_lucky_strike, "Lucky Strike NYC", TEST_GUESTS, TEST_DATE),
        (easybowl.scrape_easybowl, "Easybowl NYC", TEST_GUESTS, TEST_DATE),
    ]
    
    for scraper_func, name, *args in test_cases:
        success, count = test_scraper(scraper_func, name, *args)
        results_summary.append((name, success, count))
    
    # London Scrapers
    print("\n" + "="*60)
    print("LONDON SCRAPERS")
    print("="*60)
    
    london_test_cases = [
        (swingers.scrape_swingers_uk, "Swingers London", TEST_GUESTS, TEST_DATE),
        (electric_shuffle.scrape_electric_shuffle_london, "Electric Shuffle London", TEST_GUESTS, TEST_DATE),
        (fair_game.scrape_fair_game_canary_wharf, "Fair Game Canary Wharf", TEST_GUESTS, TEST_DATE),
        (fair_game.scrape_fair_game_city, "Fair Game City", TEST_GUESTS, TEST_DATE),
        (clays_bar.scrape_clays_bar, "Clays Bar", "Canary Wharf", TEST_GUESTS, TEST_DATE),
        (puttshack.scrape_puttshack, "Puttshack", "Bank", TEST_GUESTS, TEST_DATE),
        (flight_club_darts.scrape_flight_club_darts, "Flight Club Darts", TEST_GUESTS, TEST_DATE, "1"),
        (f1_arcade.scrape_f1_arcade, "F1 Arcade", TEST_GUESTS, TEST_DATE, "Team Racing"),
    ]
    
    for scraper_func, name, *args in london_test_cases:
        success, count = test_scraper(scraper_func, name, *args)
        results_summary.append((name, success, count))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    successful = sum(1 for _, success, _ in results_summary if success)
    total = len(results_summary)
    total_slots = sum(count for _, _, count in results_summary)
    
    print(f"\nTotal Scrapers Tested: {total}")
    print(f"Successful: {successful}")
    print(f"Failed: {total - successful}")
    print(f"Total Slots Found: {total_slots}")
    
    print("\nDetailed Results:")
    for name, success, count in results_summary:
        status = "✓" if success else "✗"
        print(f"  {status} {name}: {count} slots")
    
    return results_summary

def test_single_scraper(scraper_name):
    """Test a single scraper by name"""
    scraper_map = {
        'swingers_nyc': (swingers.scrape_swingers, "Swingers NYC", [TEST_GUESTS, TEST_DATE]),
        'swingers_london': (swingers.scrape_swingers_uk, "Swingers London", [TEST_GUESTS, TEST_DATE]),
        'electric_shuffle_nyc': (electric_shuffle.scrape_electric_shuffle, "Electric Shuffle NYC", [TEST_GUESTS, TEST_DATE]),
        'electric_shuffle_london': (electric_shuffle.scrape_electric_shuffle_london, "Electric Shuffle London", [TEST_GUESTS, TEST_DATE]),
        'lawn_club_indoor': (lawn_club.scrape_lawn_club, "Lawn Club NYC (Indoor Gaming)", [TEST_GUESTS, TEST_DATE, 'indoor_gaming']),
        'lawn_club_curling': (lawn_club.scrape_lawn_club, "Lawn Club NYC (Curling Lawns)", [TEST_GUESTS, TEST_DATE, 'curling_lawns']),
        'lawn_club_croquet': (lawn_club.scrape_lawn_club, "Lawn Club NYC (Croquet Lawns)", [TEST_GUESTS, TEST_DATE, 'croquet_lawns']),
        'spin': (spin.scrape_spin, "SPIN NYC", [TEST_GUESTS, TEST_DATE]),
        'five_iron_golf_fidi': (five_iron_golf.scrape_five_iron_golf, "Five Iron Golf NYC (FiDi)", [TEST_GUESTS, TEST_DATE, 'fidi']),
        'five_iron_golf_flatiron': (five_iron_golf.scrape_five_iron_golf, "Five Iron Golf NYC (Flatiron)", [TEST_GUESTS, TEST_DATE, 'flatiron']),
        'lucky_strike': (lucky_strike.scrape_lucky_strike, "Lucky Strike NYC", [TEST_GUESTS, TEST_DATE]),
        'easybowl': (easybowl.scrape_easybowl, "Easybowl NYC", [TEST_GUESTS, TEST_DATE]),
        'fair_game_canary_wharf': (fair_game.scrape_fair_game_canary_wharf, "Fair Game Canary Wharf", [TEST_GUESTS, TEST_DATE]),
        'fair_game_city': (fair_game.scrape_fair_game_city, "Fair Game City", [TEST_GUESTS, TEST_DATE]),
        'clays_bar': (clays_bar.scrape_clays_bar, "Clays Bar", ["Canary Wharf", TEST_GUESTS, TEST_DATE]),
        'puttshack': (puttshack.scrape_puttshack, "Puttshack", ["Bank", TEST_GUESTS, TEST_DATE]),
        'flight_club_darts': (flight_club_darts.scrape_flight_club_darts, "Flight Club Darts", [TEST_GUESTS, TEST_DATE, "1"]),
        'f1_arcade': (f1_arcade.scrape_f1_arcade, "F1 Arcade", [TEST_GUESTS, TEST_DATE, "Team Racing"]),
    }
    
    if scraper_name not in scraper_map:
        print(f"Unknown scraper: {scraper_name}")
        print(f"Available scrapers: {', '.join(scraper_map.keys())}")
        return
    
    scraper_func, name, args = scraper_map[scraper_name]
    test_scraper(scraper_func, name, *args)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        # Test single scraper
        scraper_name = sys.argv[1]
        test_single_scraper(scraper_name)
    else:
        # Test all scrapers
        test_all_scrapers()

