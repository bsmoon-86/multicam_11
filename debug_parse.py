from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    # Let's find all links containing '/products/ID'
    product_links = soup.find_all('a', href=re.compile(r'https://www.musinsa.com/products/\d+'))
    
    products_dict = {}
    
    for link in product_links:
        product_id = link.get('data-item-id')
        if not product_id:
            continue
            
        aria_label = link.get('aria-label', '')
        # If it's a generic detail page link, skip it for the product name
        if aria_label in ['상품 상세로 이동', '상품상세로 이동', '상품 상세페이지로 이동', '상세페이지로 이동']:
            # But we can store brand and price if we don't have them yet
            if product_id not in products_dict:
                products_dict[product_id] = {
                    'id': product_id,
                    'brand': link.get('data-item-brand'),
                    'price': link.get('data-price'),
                    'name': None
                }
            continue
            
        # Clean product name from aria-label
        product_name = aria_label.replace(' 상품 상세로 이동', '').replace(' 상품상세로 이동', '').strip()
        
        # If we already have this product, update its name, brand, and price
        if product_id not in products_dict:
            products_dict[product_id] = {}
            
        products_dict[product_id]['id'] = product_id
        products_dict[product_id]['brand'] = link.get('data-item-brand')
        products_dict[product_id]['price'] = link.get('data-price')
        products_dict[product_id]['name'] = product_name
        
    # Let's print the extracted list
    print(f"Extracted {len(products_dict)} unique products:")
    for idx, (pid, pinfo) in enumerate(products_dict.items()):
        print(f"{idx+1}. ID: {pid} | Brand: {pinfo.get('brand')} | Price: {pinfo.get('price')} | Name: {pinfo.get('name')}")

if __name__ == '__main__':
    main()
