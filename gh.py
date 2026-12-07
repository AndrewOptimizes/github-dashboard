import requests
import argparse
from collections import Counter

parser = argparse.ArgumentParser()
username_parser = parser.add_argument("username")
args = parser.parse_args()

username = args.username
url = f"https://api.github.com/users/{username}"

response = requests.get(url)
data = response.json()
#print(data)


print (f"{username} has {data['public_repos']} public repos and {data['followers']} followers." )
print (f"Bio: {data['bio']}")

print ("Repos:")
repo_respones = requests.get(f"{url}/repos")
repo_data = repo_respones.json()
#print (repo_data[0].keys())

total_stars = 0
total_languages = Counter()

for repo in repo_data:
    total_stars += repo['stargazers_count']
    if repo['language']:
        total_languages[repo['language']] += 1
    print (f"{repo['name']}: {repo['stargazers_count']} stars, {repo['language']}")

print (f"Total stars: {total_stars}")
print ("Top languages:")
for language, count in total_languages.most_common(3):
    print (f"  {language}: {count}")
