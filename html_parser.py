import requests
from bs4 import BeautifulSoup

CBR_URL = "https://www.cbr.ru/currency_base/daily/"

def fetch_rates_html():
    try:
        response = requests.get(CBR_URL, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        rates = {'RUB': 1.0} 
        table = soup.find('table', {'class': 'data'})
        rows = table.find_all('tr')[1:] 

        for row in rows:
            cols = row.find_all('td')
            char_code = cols[1].text.strip()
            nominal = int(cols[2].text.strip())
            value = float(cols[4].text.strip().replace(',', '.'))
            rates[char_code] = value / nominal

        return rates
    except Exception as e:
        raise RuntimeError(f"Ошибка при получении данных: {e}")
