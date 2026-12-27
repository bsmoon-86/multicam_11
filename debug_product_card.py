from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    # Let's find one product link
    product_links = soup.find_all('a', href=re.compile(r'https://www.musinsa.com/products/\d+'))
    print(f"Found {len(product_links)} product links.")
    
    if product_links:
        link = product_links[0]
        print("\n--- Examining Product Link ---")
        print(f"Tag: {link.name}")
        print(f"Href: {link.get('href')}")
        print(f"Classes: {link.get('class')}")
        print(f"Attributes: {list(link.attrs.keys())}")
        
        # Let's print parent elements
        curr = link.parent
        for depth in range(5):
            if not curr:
                break
            print(f"Parent Depth {depth}: <{curr.name}> class={curr.get('class')} attrs={list(curr.attrs.keys())}")
            curr = curr.parent
            
        # Let's find the card container.
        # Typically a product card has: image, brand, name, price.
        # Let's see the text contents of the link itself and its siblings
        print("\n--- Sibling text contents under parent ---")
        parent = link.parent
        for child in parent.children:
            if child.name:
                text = child.get_text(separator=' | ').strip()
                print(f"Child <{child.name}> class={child.get('class')} text={text[:100]}")

if __name__ == '__main__':
    main()
