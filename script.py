import requests
from bs4 import BeautifulSoup
import os

url = "https://www.bbc.com/news"

try:
    response= requests.get(url)
    response.raise_for_status()
    html_content = response.text
except requests.exceptions.RequestException as e:
    print(f"Error fetching the URL: {e}")
    exit()

soup = BeautifulSoup(html_content,'html.parser')
headlines = soup.find_all('h2')

headline_list = []
for headline in headlines:
    text = headline.get_text(strip=True)
    if text:
        headline_list.append(text)

output_filename = "news_headlines.txt"
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, output_filename)

try:
    with open(file_path, 'w', encoding = 'utf-8') as file:
        for headline in headline_list:
            file.write(headline + '\n')
    print(f"Successfully scraped {len(headline_list)} headlines and saved them to {output_filename}.")

except IOError as e:
    print(f"Error writing to file:{e}")        