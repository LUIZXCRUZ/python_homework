import pandas as pd

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

driver.get("https://top10.owasp.org/2025/")

risks = driver.find_elements(
    By.XPATH,
    "//a[contains(@href, '_2025-')]"
)

print("Total matching links:", len(risks))

for risk in risks:
    print(risk.text)

results = []
seen_urls = set()

for risk in risks:
    title = risk.text.strip()
    url = risk.get_attribute("href")

    if (
        title 
        and url 
        and "/2025/A" in url 
        and url not in seen_urls
    ):

        seen_urls.add(url)

        results.append({
            "Title": title, 
            "URL": url
        })

print("Unique risks found:", len(results))

for item in results: 
    print(item)

df = pd.DataFrame(results)

df.to_csv("owasp_top_10.csv", index=False)

print("OWASP data saved successfully!")

driver.quit()