import requests
import requests_cache
from bs4 import BeautifulSoup
from urllib.parse import urljoin

if __name__ == '__main__':
    MAIN_DOC_URL = 'https://docs.python.org/3/whatsnew/'
    session = requests_cache.CachedSession()
    response = session.get(MAIN_DOC_URL)
    soup = BeautifulSoup(response.text, 'lxml')

    main_div = soup.find('section', attrs={'id': 'what-s-new-in-python'})
    div_with_ul = main_div.find('div', attrs={'class': 'toctree-wrapper'})
    sections_by_python = div_with_ul.find_all('li', attrs={'class': 'toctree-l1'})
    
    for i in sections_by_python:
        tag_a = i.find('a')
        href = tag_a['href']
        main_url = urljoin(MAIN_DOC_URL, href)
        print(main_url)