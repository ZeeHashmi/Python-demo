from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

# --- Setup Chrome Options ---
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-infobars")
options.add_argument("--disable-extensions")

# Launch Chrome browser
driver = webdriver.Chrome(options=options)

# --- Step 1: Go to YouTube ---
driver.get("https://www.youtube.com")
time.sleep(2)

# --- Step 2: Search for the song ---
search_box = driver.find_element(By.NAME, "search_query")
song = "Akon Amack that"   # 👈 change this if you want another Akon song
search_box.send_keys(song)
search_box.send_keys(Keys.RETURN)
time.sleep(3)

# --- Step 3: Find all video results ---
videos = driver.find_elements(By.XPATH, '//*[@id="video-title"]')

# --- Step 4: Look for a video with "Akon" in the title ---
akon_videos = [v for v in videos if "akon" in (v.get_attribute("title") or "").lower()]

if len(akon_videos) >= 2:
    print("Playing 2nd Akon video:", akon_videos[1].get_attribute("title"))
    akon_videos[1].click()
elif akon_videos:
    print("Only one Akon video found, playing:", akon_videos[0].get_attribute("title"))
    akon_videos[0].click()
else:
    print("No video with 'Akon' found in the title.")

# --- Step 5: Wait up to 15s for "Skip Ad" button ---
try:
    skip_button = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "ytp-ad-skip-button-container")
        )
    )
    skip_button.click()
    print("Skipped ad ✅")
except TimeoutException:
    print("No skippable ad appeared ⏭️")

# --- Step 6: Let the song play ---
time.sleep(60)  # keep playing for 1 minute (adjust as needed)

# Close browser
driver.quit()
