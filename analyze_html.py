from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    print("=== Analyzing Ancestors of Product Price Element ===")
    
    # We want a real price element like "20,150원" (or containing '원' and having number)
    price_elems = soup.find_all(string=re.compile(r'\d{1,3},\d{3}원?'))
    
    target_pe = None
    for pe in price_elems:
        text = pe.strip()
        # Find one that represents product price (like 20,150원 or 18,500원)
        # Let's check if the parent or grandparent contains styled-components classes or product structures
        # e.g., Let's avoid the big counts like 125,433
        if ',' in text and (text.endswith('원') or int(text.replace(',', '').replace('원', '')) < 100000):
            target_pe = pe
            break

    if target_pe:
        text = target_pe.strip()
        print(f"\n--- Ancestor chain for product price: '{text}' ---")
        curr = target_pe.parent
        chain = []
        while curr and curr.name != 'body':
            chain.append(curr)
            curr = curr.parent
        
        for idx, node in enumerate(chain):
            print(f"Depth {idx}: <{node.name}> class={node.get('class')} attrs={list(node.attrs.keys())}")
        
        # Let's inspect the HTML of depth 4 or 5 or 6, which should correspond to a product item container
        print("\n--- HTML Snippet from Depth 5 ---")
        if len(chain) > 5:
            print(chain[5].prettify()[:2500])
            
        # Let's print out all texts inside Depth 5 to see brand and product name
        print("\n--- Texts inside Depth 5 ---")
        if len(chain) > 5:
            print(chain[5].get_text(separator=' | ').strip())
            
        # Let's also inspect Depth 6
        print("\n--- Texts inside Depth 6 ---")
        if len(chain) > 6:
            print(chain[6].get_text(separator=' | ').strip()[:1000])

if __name__ == '__main__':
    main()
