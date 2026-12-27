from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    product_links = soup.find_all('a', class_='gtm-select-item', href=re.compile(r'https://www.musinsa.com/products/\d+'))
    
    text_links = []
    for link in product_links:
        # Check if it has an image child
        if link.find('img'):
            continue
            
        aria_label = link.get('aria-label', '').strip()
        # Skip if generic
        if aria_label in ['상품 상세로 이동', '상품상세로 이동']:
            continue
            
        text_links.append(link)
            
    print(f"Found {len(text_links)} text product links after filtering.")
    
    results = []
    for idx, link in enumerate(text_links):
        parent_container = link.parent
        
        # 1. Brand name (Korean)
        brand_link = parent_container.find('a', href=re.compile(r'/brand/'))
        brand_ko = brand_link.text.strip() if brand_link else None
        brand_en = link.get('data-item-brand')
        
        # 2. Product Name
        name_span = link.find('span')
        product_name = name_span.text.strip() if name_span else link.text.strip()
        
        # 3. Price
        # Search for a text block ending with "원" inside the parent_container
        price_text = None
        price_elements = parent_container.find_all(string=re.compile(r'\d{1,3},\d{3}원'))
        if price_elements:
            price_text = price_elements[0].strip()
        else:
            # Fallback to data-price
            data_price = link.get('data-price')
            if data_price:
                price_text = f"{int(data_price):,}원"
                
        results.append({
            'brand_ko': brand_ko,
            'brand_en': brand_en,
            'product_name': product_name,
            'price': price_text,
            'id': link.get('data-item-id')
        })
        
    for idx, r in enumerate(results[:15]):
        print(f"Product {idx+1}:")
        print(f"  ID: {r['id']}")
        print(f"  Brand (KO): {r['brand_ko']} | Brand (EN): {r['brand_en']}")
        print(f"  Name: {r['product_name']}")
        print(f"  Price: {r['price']}")

if __name__ == '__main__':
    main()
