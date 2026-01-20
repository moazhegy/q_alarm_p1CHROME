from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import schedule
import time

def play_quran_radio():
    print("Opening YouTube and clicking Play...")

    # Use a clean Chrome profile to skip cookie popups and avoid blank screen
    service = Service(r"C:\Users\aboyounis\Desktop\chromedriver-win32\chromedriver.exe")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument(r"user-data-dir=C:\Users\aboyounis\selenium_profile")  # Clean profile folder
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://www.youtube.com/watch?v=G8yriZnD5D8")  # Cairo Quran Radio livestream

    time.sleep(5)  # Wait for video to load
    driver.refresh()

    try:
        # Click Play if needed
        play_button = driver.find_element(By.CSS_SELECTOR, "button.ytp-large-play-button")
        play_button.click()
        print("Playback started.")
    except:
        print("Play button not found — might already be playing.")

    # Browser stays open
    print("Stream is playing. Browser will remain open.")

# Schedule the alarm (24-hour format)
schedule.every().day.at("06:15").do(play_quran_radio)

# Keep script running
while True:
    # Calculate how many seconds until the 06:15 alarm
    next_run = schedule.idle_seconds()
    
    if next_run is None:
        # No more tasks scheduled
        break
    elif next_run > 0:
        # Sleep until the exact moment it needs to run
        print(f"Next alarm in {int(next_run // 3600)}h {int((next_run % 3600) // 60)}m. Sleeping...")
        time.sleep(next_run)
    
    schedule.run_pending()

