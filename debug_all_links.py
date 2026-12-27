from bs4 import BeautifulSoup

def main():
    with open('musinsa_page.html', 'r', encoding='utf-8') as f:
        html = f.read()
        
    soup = BeautifulSoup(html, 'html.parser')
    
    links = soup.find_all('a', href=True)
    print(f"Found {len(links)} total links.")
    
    unique_hrefs = sorted(list(set(link.get('href') for link in links)))
    print("Some href patterns:")
    for href in unique_hrefs[:50]:
        print(href)

if __name__ == '__main__':
    main()
