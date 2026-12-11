import requests
import argparse
from collections import Counter
import sys

parser = argparse.ArgumentParser()
username_parser = parser.add_argument("username")
args = parser.parse_args()

username = args.username
url = f"https://api.github.com/users/{username}"

def get_json(address, settings):
    try:
        response = requests.get(address, params=settings, timeout=10)
    except requests.exceptions.Timeout:
        sys.exit("Error: Github took too long to answer.")
    except requests.exceptions.ConnectionError:
        sys.exit("Error: can't reach Github. Check your internet.")

    if response.status_code == 404:
        sys.exit(f"Error: user {username} not found")
    if response.status_code == 403 or response.status_code == 429:
        sys.exit(f"Error: API rate limit exceeded, please try again in 1 hour")
    return response.json()

data = get_json(url, {})

print (f"{username} has {data['public_repos']} public repos and {data['followers']} followers." )
print (f"Bio: {data['bio']}")

print ("Repos:")
all_repos = []
page = 1

while True:
    repo_data = get_json(f"{url}/repos", {"per_page": 100, "page": page})
    if not repo_data:
        break
    all_repos.extend(repo_data)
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
