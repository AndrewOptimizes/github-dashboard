import requests

username = "AndrewOptimizes"
url = f"https://api.github.com/users/{username}"

response = requests.get(url)
print (response.status_code)

data = response.json()
#print(data)


print (f"{username} has {data['public_repos']} publice repos and {data['followers']} followers." )
print (f"Bio: {data['bio']}")
