from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    # Let's find all links containing '/goods/' or matching goods URL
    goods_links = soup.find_all('a', href=re.compile(r'/goods/\d+'))
    print(f"Found {len(goods_links)} links containing '/goods/ID'")
    
    # Print the outer HTML of the first few goods links
    for i, link in enumerate(goods_links[:10]):
        print(f"\n--- Link {i} ---")
        print(f"href: {link.get('href')}")
        print(f"classes: {link.get('class')}")
        # Print parent class
        print(f"parent name: {link.parent.name}, classes: {link.parent.get('class')}")
        # Print some text content of link or parent
        print(f"text: {link.get_text(separator=' ').strip()[:200]}")

if __name__ == '__main__':
    main()
