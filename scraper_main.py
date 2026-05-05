import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import time

chrome_options = Options()
chrome_options.add_argument('--headless')

driver = webdriver.Chrome(options=chrome_options)

def scrape_jobs():
    driver.get("https://remoteok.com/remote-engineer-jobs")
    time.sleep(5)

    job_cards=driver.find_elements(By.CSS_SELECTOR,"tr.job")

    scraped_data=[]
    for card in job_cards:
        title=card.find_element(By.TAG_NAME,"h2").text
        company=card.find_element(By.TAG_NAME,"h3").text

        try:
            salary=card.find_elements(By.CLASS_NAME,"location")[-1].text
        except NoSuchElementException:
            salary="Not Listed"
        scraped_data.append([title,company,salary])

    with open('jobs_output.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Job Title","Company","Salary/Location"])
        writer.writerows(scraped_data)

    print(f"Successfully scraped {len(scraped_data)} jobs!")

if __name__ == "__main__":
    scrape_jobs()
    driver.quit()
