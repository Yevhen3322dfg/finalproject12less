import requests
from bs4 import BeautifulSoup

URL = "https://www.khm.gov.ua/all-news"

html = requests.get(URL).text
soup = BeautifulSoup(html, "html.parser")

news_items = soup.find_all("div", class_="node node--view-mode-teaser")

top_news = None
max_views = -1

for item in news_items:

    title_tag = item.find("h2")
    title = title_tag.get_text(strip=True) if title_tag else "Без назви"


    link_tag = item.find("a")
    link = "https://www.khm.gov.ua" + link_tag["href"] if link_tag else ""


    date_tag = item.find("span", class_="date")
    date = date_tag.get_text(strip=True) if date_tag else "Невідомо"


    views_tag = item.find("span", class_="views")
    try:
        views = int(views_tag.get_text(strip=True)) if views_tag else 0
    except:
        views = 0


    if views > max_views:
        max_views = views
        top_news = (title, link, views, date)















