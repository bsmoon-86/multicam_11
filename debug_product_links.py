from bs4 import BeautifulSoup

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    links = soup.find_all('a', href=True)
    unique_hrefs = sorted(list(set(link.get('href') for link in links)))
    
    print("Links with 'goods' or 'product' or similar:")
    found = False
    for href in unique_hrefs:
        if 'goods' in href or 'product' in href or 'category' in href:
            print(href)
            found = True
            
    if not found:
        print("None found!")

if __name__ == '__main__':
    main()
