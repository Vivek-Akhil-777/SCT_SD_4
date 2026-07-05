import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_books_toscrape():
    url = "http://books.toscrape.com/"
    response = requests.get(url)
    
    if response.status_code != 200:
        print(f"Failed to retrieve page. Status code: {response.status_code}")
        return
        
    soup = BeautifulSoup(response.content, 'html.parser')
    products_data = []
    
    book_containers = soup.find_all('article', class_='product_pod')
    
    for book in book_containers:
        title_element = book.find('h3').find('a')
        title = title_element['title'] if title_element and 'title' in title_element.attrs else "N/A"
        
        price_element = book.find('p', class_='price_color')
        price = price_element.text.strip() if price_element else "N/A"
        
        rating_element = book.find('p', class_='star-rating')
        rating = rating_element['class'][1] if rating_element and len(rating_element['class']) > 1 else "N/A"
        
        products_data.append({
            "Product Name": title,
            "Price": price,
            "Rating": rating + " Stars"
        })
        
    df = pd.DataFrame(products_data)
    df.to_csv("books_data.csv", index=False, encoding='utf-8')
    print(f"Success! {len(products_data)} items scraped and saved to 'books_data.csv'.")

if __name__ == "__main__":
    scrape_books_toscrape()