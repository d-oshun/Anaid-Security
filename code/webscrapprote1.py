import requests
from bs4 import BeautifulSoup
# URL = str(input())
# url_split = url_split.slipt("/")
# print(url_split)
URL = "https://apps.apple.com/us/app/instagram/id389801252/"

r = requests.get(URL)

soup = BeautifulSoup(r.content, 'html5lib')

# data = []
# for row in soup.findAll('span', attrs={'class': 'privacy-type__grid-content privacy-type__data-category-heading'}):
#     data.append(row.text)
# print(data)
tag = soup.find('meta', attrs={'name' : 'apple:content_id'})
if tag and 'content' in tag.attrs:
     app_id = tag['content']
print(app_id)
# app id = <meta name="apple:content_id" content="389801252"> ex.instagram

risk_score = 0

nonspecial_personal_data = ["name", "address", "phone number", "email", "purchases",  "Contact Info", "Identifiers", "Purchases", "Contacts", "User Content", "Search History", "Browsing History", "Identifiers"]

sensitive_personal_data = ["location","credit card number", "bank account number", "passport number", "driver's license number", ]

for i in data:
    if i in nonspecial_personal_data:
        risk_score += 1
    elif i in sensitive_personal_data:
        risk_score += 2
print(risk_score)
if risk_score >= 2:
    print("This app is not safe to use")
else:
    print("This app is safe to use")


    