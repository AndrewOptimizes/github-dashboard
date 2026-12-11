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


print (f"{username} has {data['public_repos']} public repos and {data['followers']} followers." )
print (f"Bio: {data['bio']}")

print ("Repos:")
#setup
all_repos = []
page = 1

#loop
while True:
#ask
    repos_response = requests.get(f"{url}/repos", params= {"per_page": 100, "page": page})
    repo_data = repos_response.json()

#check
    if not repo_data:
        break

#keep
    all_repos.extend(repo_data)
#next
    page += 1



total_stars = 0
total_languages = Counter()

for repo in all_repos:
    total_stars += repo['stargazers_count']
    if repo['language']:
        total_languages[repo['language']] += 1
    print (f"{repo['name']}: {repo['stargazers_count']} stars, {repo['language']}")

print (f"Total stars: {total_stars}")
print ("Top languages:")
for language, count in total_languages.most_common(3):
    print (f"  {language}: {count}")
