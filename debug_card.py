from bs4 import BeautifulSoup
import re

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    price_elems = soup.find_all(string=re.compile(r'\d{1,3},\d{3}'))
    
    target_pe = None
    for pe in price_elems:
        text = pe.strip()
        # Find product price (e.g. 20,150원 or 49,900원)
        if ',' in text and not text.endswith('') and int(text.replace(',', '').replace('원', '').replace('', '')) < 100000:
            target_pe = pe
            break
            
    if not target_pe:
        # Fallback to any element with a comma and less than 100k
        for pe in price_elems:
            try:
                val = int(pe.strip().replace(',', '').replace('원', '').replace('', ''))
                if val < 100000:
                    target_pe = pe
                    break
            except ValueError:
                continue

    if target_pe:
        curr = target_pe.parent
        chain = []
        while curr and curr.name != 'body':
            chain.append(curr)
            curr = curr.parent
            
        # Write depth 5 ancestor's HTML to card_structure.html
        if len(chain) > 5:
            container = chain[5]
            with open('card_structure.html', 'w', encoding='utf-8') as out:
                out.write(container.prettify())
            print("Successfully saved card_structure.html")
            
            # Let's write the text list of the card
            with open('card_text.txt', 'w', encoding='utf-8') as out:
                out.write(container.get_text(separator='\n'))
            print("Successfully saved card_text.txt")
        else:
            print(f"Chain is too short: {len(chain)}")
    else:
        print("Target price element not found")

if __name__ == '__main__':
    main()
