from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

def main():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

    driver = webdriver.Chrome(options=options)
    try:
        url = "https://www.musinsa.com/category/001001/goods?gf=A"
        print(f"Connecting to {url}...")
        driver.get(url)
        time.sleep(5)  # Wait for page to render fully
        
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        with open('musinsa_page.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())  # Write the entire HTML
            
        print("HTML saved to musinsa_page.html. Analyzing tags...")
        
        # Let's search for typical keywords in the HTML using python
        # Let's find some elements that look like products.
        # We can find all class names used on the page.
        # Let's search for text containing "커버낫", "무신사", "아디다스" etc to see what tags they are in.
        
    finally:
        driver.quit()

if __name__ == '__main__':
    main()
