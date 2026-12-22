import requests

id = input("Enter the post ID: ")
url = "https://jsonplaceholder.typicode.com/posts/" + id

response = requests.get(url)

print(response.status_code) 
print(response.json())