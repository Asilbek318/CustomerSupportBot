import requests
from bs4 import BeautifulSoup

def scrape_booktech():
    url = "https://booktech.uz"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.encoding = 'utf-8'
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            # Saytdagi sarlavha va matnlarni yig'amiz
            tags = soup.find_all(['h1', 'h2', 'h3', 'p'])
            collected_data = ""
            for tag in tags:
                text = tag.get_text().strip()
                if len(text) > 25:
                    collected_data += text + "\n"
            return collected_data
        return "Sayt ma'lumotlarini yuklab bo'lmadi."
    except Exception as e:
        return f"Scraping xatosi: {e}"