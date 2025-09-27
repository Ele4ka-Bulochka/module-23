import requests
from bs4 import BeautifulSoup

# Открываем файл для записи (режим 'w' - перезапись, 'a' - дозапись)
with open('quotes.txt', 'w', encoding='utf-8') as file:
    for page in range(1, 10):
        print(f'PARSING PAGE {page}')
        url = f'https://quotes.toscrape.com/page/{page}'
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'lxml')
        quotes = soup.find_all('span', class_='text')
        authors = soup.find_all('small', class_='author')

        dt = {}

        for i in range(len(quotes)):
            dt[authors[i].text] = quotes[i].text

        # Записываем данные в файл
        file.write(f'PAGE {page}\n')
        file.write('=' * 50 + '\n')

        for author, quote in dt.items():
            file.write(f'Автор: {author}\n')
            file.write(f'Цитата: {quote}\n')
            file.write('-' * 30 + '\n')

        file.write('\n')  # Пустая строка между страницами

        print(dt)
        print('============')

print("Данные успешно сохранены в файл 'quotes.txt'")

