from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    product_links = soup.find_all('a', href=re.compile(r'https://www.musinsa.com/products/\d+'))
    print(f"Found {len(product_links)} product links.")
    
    for i, link in enumerate(product_links[:10]):
        print(f"\nProduct {i}:")
        print(f"  Href: {link.get('href')}")
        print(f"  id (data-item-id): {link.get('data-item-id')}")
        print(f"  Brand (data-item-brand): {link.get('data-item-brand')}")
        print(f"  Price (data-price): {link.get('data-price')}")
        print(f"  Aria-label: {link.get('aria-label')}")
        
        # Let's see if there is any other way to get the product name
        # Some times aria-label has the product name, let's see.
        # Let's print out the text inside the sibling div
        sibling_div = link.parent.find('div', class_=re.compile(r'sc-'))
        if sibling_div:
            # Sibling div contains brand name and product name
            print(f"  Sibling text: {sibling_div.get_text(separator=' | ').strip()}")
            
            # Let's inspect the tags inside sibling_div
            # Typically brand is a link/span, product name is a link/span
            for idx, a_tag in enumerate(sibling_div.find_all('a')):
                print(f"    a_tag {idx} href: {a_tag.get('href')} | text: {a_tag.text.strip()}")

if __name__ == '__main__':
    main()
