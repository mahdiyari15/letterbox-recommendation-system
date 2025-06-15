from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import csv
import re

driver_path = "C:/Users/Shahab/Desktop/Semester 4/data_science/project_phase1/Web Scrapping/Chrome driver/chromedriver.exe"
service = Service(driver_path)
driver_imdb = webdriver.Chrome(service=service)
wait = WebDriverWait(driver_imdb, 15)

url = "https://www.imdb.com/chart/top/"
driver_imdb.get(url)

wait = WebDriverWait(driver_imdb, 10)
wait.until(EC.presence_of_element_located((By.XPATH, "//li[@class='ipc-metadata-list-summary-item']//h3")))

titles = driver_imdb.find_elements(By.XPATH, "//li[@class='ipc-metadata-list-summary-item']//h3")
titles_text_set = set()

for title in titles:
        txt = title.text.strip()
        txt = re.sub(r"^\d+\.\s*", "", txt)
        titles_text_set.add(txt)

driver_imdb.quit()

for i in range(10):
    driver_letterboxd = webdriver.Chrome(service=service)
    wait = WebDriverWait(driver_letterboxd, 15)

    url = f"https://letterboxd.com/films/popular/page/{i+1}/"
    driver_letterboxd.get(url)

    consent_button = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(@class, 'fc-button fc-cta-consent fc-primary-button')]")
    ))
    consent_button.click()  
    
    wait.until(EC.presence_of_all_elements_located((By.XPATH, "//span[contains(@class, 'frame-title')]")))
    titles = driver_letterboxd.find_elements(By.XPATH, "//span[contains(@class, 'frame-title')]")
    for t in titles:
        titles_text_set.add(t.get_attribute("textContent").strip()[:-7])

    print(len(titles_text_set))
    driver_letterboxd.quit()

output_file = "./movie_titles.csv"

with open(output_file, mode='w', newline='', encoding="utf-8") as titles_file:
    writer = csv.writer(titles_file)
    writer.writerow(["movie_title"])
    
    for title in titles_text_set:
        writer.writerow([title])