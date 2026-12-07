import requests

username = "AndrewOptimizes"
url = f"https://api.github.com/users/{username}"

response = requests.get(url)
print (response.status_code)

data = response.json()
#print(data)


print (f"{username} has {data['public_repos']} public repos and {data['followers']} followers." )
print (f"Bio: {data['bio']}")

print ("Repos:")
repo_respones = requests.get(f"{url}/repos")
repo_data = repo_respones.json()
#print (repo_data[0].keys())

for repo in repo_data:
    print (f"{repo['name']}: {repo['stargazers_count']} stars, {repo['language']}")