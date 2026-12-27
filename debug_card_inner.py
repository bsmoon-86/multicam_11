from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    product_links = soup.find_all('a', href=re.compile(r'https://www.musinsa.com/products/\d+'))
    
    if product_links:
        link = product_links[0]
        # Let's inspect Parent Depth 2, which should contain the entire item card (both image and text info)
        card_container = link.parent.parent.parent  # depth 2 ancestor
        
        with open('one_card.html', 'w', encoding='utf-8') as out:
            out.write(card_container.prettify())
            
        print("Saved depth 2 container to one_card.html")
        print(card_container.prettify()[:1000])

if __name__ == '__main__':
    main()
