import time
import pandas as pd
import datetime
import requests
from bs4 import BeautifulSoup
     
HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
        )
    }
     
     
def fetching_content(url):
        session = requests.Session()
        response = session.get(url, headers=HEADERS)
        try:
            response.raise_for_status()
            return response.content
        except requests.exceptions.RequestException as e:
            print(f"Terjadi kesalahan ketika melakukan requests terhadap {url}: {e}")
            return None
     
     
def extract_fashion_data(product):
    title = product.find('h3', class_='product-title').text.strip()
    price = product.select_one('.price').text.strip()
    details = product.find('div', class_='product-details').find_all('p')
    rating = details[0].text.strip()
    color = details[1].text.strip()
    size = details[2].text.strip()
    gender = details[3].text.strip()
    timestamp = datetime.datetime.now()
          
    fashion = {
            "Title": title,
            "Price": price,
            "Rating":rating,
            "Colors": color,
            "Size": size,
            "Gender": gender,
            "Timestamp" :timestamp
        }
          
    return fashion

     
def scrape_product(base_url):
        data = []
        page_label = ''
        page_number = 1
     
        while True:
            url = base_url.format(page_label)
            print(f"Scraping halaman: {url}")
     
            content = fetching_content(url)
            if content:
                soup = BeautifulSoup(content, "html.parser")
                products_element = soup.find_all('div', class_='collection-card')
                for product in products_element:
                    fashion = extract_fashion_data(product)
                    data.append(fashion)
     
                next_button = soup.find('li', class_='page-item next disabled')

                if not next_button :
                    page_number += 1
                    page_label = 'page' + str(page_number)
                    time.sleep(2)

                else:
                    print('sudah mencapai halaman terakhir!')
                    break
            
            else:
                break
     
        return data
     
     
def extract_main():
        BASE_URL = 'https://fashion-studio.dicoding.dev/{}'
        all_fashion_data = scrape_product(BASE_URL)
        df = pd.DataFrame(all_fashion_data)

        return df
     
     
if __name__ == '__main__':
        extract_main()