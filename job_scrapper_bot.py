from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import time

driver = webdriver.Edge()
driver.get("https://www.naukri.com")
driver.maximize_window()

wait = WebDriverWait(driver, 15)

# Close popup
try:
    close_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[contains(@class,'crossIcon')]"))
    )
    close_btn.click()
except:
    pass

# Search job
search_box = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'skills')]"))
)

search_box.send_keys("Python Developer")
search_box.send_keys(Keys.RETURN)

all_jobs = []

# Pagination loop
for page in range(2):

    jobs = wait.until(
        EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class,'srp-jobtuple-wrapper')]"))
    )

    for job in jobs:
        try:
            title = job.find_element(By.XPATH, ".//a").text
            company = job.find_element(By.XPATH, ".//a[contains(@class,'comp-name')]").text
            location = job.find_element(By.XPATH, ".//span[contains(@class,'loc')]").text

            all_jobs.append([title, company, location])

        except:
            continue

    # Go to next page
    try:
        next_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@class,'fright')]"))
        )
        next_btn.click()
        time.sleep(3)
    except:
        break

# Save to CSV
with open("jobs.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Company", "Location"])
    writer.writerows(all_jobs)

print("✅ Data saved successfully!")
driver.quit()