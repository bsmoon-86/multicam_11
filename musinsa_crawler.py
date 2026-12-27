import time
import re
import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def crawl_musinsa(url):
    print(f"Starting Musinsa crawler for URL: {url}")
    
    # 1. Setup Selenium Headless Chrome Options
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    # Initialize WebDriver
    driver = webdriver.Chrome(options=options)
    
    try:
        # Load the page
        print("Connecting to the webpage...")
        driver.get(url)
        time.sleep(3)  # Wait for initial load
        
        # 2. Scroll down gradually to trigger lazy-loaded product cards
        print("Scrolling down to load all items...")
        last_height = driver.execute_script("return document.body.scrollHeight")
        
        current_pos = 0
        scroll_increment = 1000
        while current_pos < last_height:
            driver.execute_script(f"window.scrollTo(0, {current_pos});")
            current_pos += scroll_increment
            time.sleep(0.5)
            # Update scroll height in case page loaded more items and height increased
            last_height = driver.execute_script("return document.body.scrollHeight")
            
        # Final scroll to bottom and wait
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2.5)
        
        # 3. Parse with BeautifulSoup
        print("Parsing page source...")
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        # Find all product links matching the pattern
        product_links = soup.find_all('a', class_='gtm-select-item', href=re.compile(r'https://www.musinsa.com/products/\d+'))
        
        results = []
        seen_ids = set()
        
        for link in product_links:
            # Skip image links
            if link.find('img'):
                continue
                
            aria_label = link.get('aria-label', '').strip()
            # Skip generic detail page links
            if aria_label in ['상품 상세로 이동', '상품상세로 이동', '상품 상세페이지로 이동', '상세페이지로 이동']:
                continue
                
            product_id = link.get('data-item-id')
            if not product_id or product_id in seen_ids:
                continue
                
            seen_ids.add(product_id)
            
            # Sibling/Parent elements container for this product
            parent_container = link.parent
            
            # 1) Brand Name (Korean)
            brand_link = parent_container.find('a', href=re.compile(r'/brand/'))
            brand_ko = brand_link.text.strip() if brand_link else "N/A"
            
            # Brand Name (English)
            brand_en = link.get('data-item-brand', 'N/A')
            
            # 2) Product Name
            name_span = link.find('span')
            product_name = name_span.text.strip() if name_span else link.text.strip()
            
            # 3) Price
            # Try to get the actual price from the text ending with '원' inside parent container
            price_text = None
            price_elements = parent_container.find_all(string=re.compile(r'\d{1,3},\d{3}원'))
            if price_elements:
                price_text = price_elements[0].strip()
            else:
                # Fallback to data-price attribute formatted as currency
                data_price = link.get('data-price')
                if data_price:
                    price_text = f"{int(data_price):,}원"
                else:
                    price_text = "N/A"
                    
            product_url = link.get('href')
            
            results.append({
                '상품ID': product_id,
                '브랜드(한글)': brand_ko,
                '브랜드(영문)': brand_en,
                '제품명': product_name,
                '가격': price_text,
                '상품링크': product_url
            })
            
        print(f"Successfully scraped {len(results)} products.")
        
        # 4. Save to pandas DataFrame and export to CSV
        if results:
            df = pd.DataFrame(results)
            csv_filename = "musinsa_goods.csv"
            df.to_csv(csv_filename, index=False, encoding='utf-8-sig')
            print(f"Saved results to {csv_filename} successfully!")
            print("\nPreview of scraped data:")
            print(df.head(10).to_string())
        else:
            print("No products found to save.")
            
    finally:
        driver.quit()
        print("Browser closed.")

if __name__ == '__main__':
    target_url = "https://www.musinsa.com/category/001001/goods?gf=A"
    crawl_musinsa(target_url)
