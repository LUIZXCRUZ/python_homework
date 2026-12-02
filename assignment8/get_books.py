import pandas as pd 
import json 

from selenium import webdriver 
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

driver.get("https://books.toscrape.com/")

books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")

print("Total books found:", len(books))

results = []

for book in books:
    title_element = book.find_element(By.CSS_SELECTOR, "h3 a")
    title = title_element.get_attribute("title")

    price_element = book.find_element(By.CSS_SELECTOR, "p.price_color")
    price = price_element.text

    rating_element = book.find_element(By.CSS_SELECTOR, "p.star-rating")
    rating_class = rating_element.get_attribute("class")

    rating = rating_class.split()[1]

    book_data = {
        "Title": title, 
        "Price": price,
        "Rating": rating
    }

    results.append(book_data)

    print(title, price, rating)

df = pd.DataFrame(results)

print(df)

df.to_csv("get_books.csv", index=False)

with open ("get_books.json", "w", encoding="utf-8") as json_file:
    json.dump(results, json_file, indent=4)

print("JSON file saved successfully!")

driver.quit()