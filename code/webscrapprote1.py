import requests
from bs4 import BeautifulSoup
# URL = str(input())
# url_split = url_split.slipt("/")
# print(url_split)
URL = "https://apps.apple.com/us/app/instagram/id389801252/"

r = requests.get(URL)

soup = BeautifulSoup(r.content, 'html5lib')

# data = ""
# for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
#     data = data + " " + row.text

tag = soup.find('meta', attrs={'name' : 'apple:content_id'})
if tag and 'content' in tag.attrs:
    app_id = tag['content']
with open("file1.txt", "w") as f:
    f.write(app_id)
# app id = <meta name="apple:content_id" content="389801252"> ex.instagram