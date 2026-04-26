import requests
# request module is used to process request on api 
# Query is user selected news option
query=input("Enter the query you want: ")
# like Cricket , Politics etc
key="897a791e2350482f97ee4ec1xxxxxx"
url=f"https://newsapi.org/v2/everything?q={query}&from=2026-03-26&sortBy=publishedAt&apiKey={key}"
data=requests.get(url)
# request fetch data from api in text format
r=data.json()      #heir fetch data is being converted into json format
articles= r["articles"]   #Reach to the value for key  "articles" 
for article in articles:
    print(article["url"]) #Get the value of url key
    print(article["title"])