import requests
import argparse
from collections import Counter
import sys
import os 
from dotenv import load_dotenv

# Adds token to every request and returns friendly errors if applicable
def get_json(address, settings):
    # handling exception errors that occur before Github answers
    try:
        response = requests.get(address, params=settings, headers={"Authorization": f"Bearer {token}"}, timeout=10)
    except requests.exceptions.Timeout:
        sys.exit("Error: Github took too long to answer.")
    except requests.exceptions.ConnectionError:
        sys.exit("Error: can't reach Github. Check your internet.")
    # Explains status errors returned by Github for user to correct
    if response.status_code == 404:
        sys.exit(f"Error: user {username} not found")
    if response.status_code == 401  :
        sys.exit(f"Error: GitHub rejected your token")
    if response.status_code == 403 or response.status_code == 429:
        sys.exit(f"Error: API rate limit exceeded, please try again in 1 hour")
    return response.json()

parser = argparse.ArgumentParser()
username_parser = parser.add_argument("username")
args = parser.parse_args()

username = args.username
url = f"https://api.github.com/users/{username}"

# keeps token in .env file and never deployed to GitHub. Stops any request if token is missing
load_dotenv()
token = os.getenv("GITHUB_TOKEN")
if not token:
    sys.exit("Error: no GITHUB_TOKEN found in .env file")


data = get_json(url, {})

print (f"{username} has {data['public_repos']} public repos and {data['followers']} followers." )
print (f"Bio: {data['bio']}")

print ("Repos:")
all_repos = []
page = 1

# loop through pages to get all repos, otherwise only show first page
while True:
    repo_data = get_json(f"{url}/repos", {"per_page": 100, "page": page})
    if not repo_data:   # stops when page is empty, otherwise keep collecting repos and go to next page
        break
    all_repos.extend(repo_data)
    page += 1



total_stars = 0
total_languages = Counter()

# loop through stars and languages to get a total count
for repo in all_repos:
    total_stars += repo['stargazers_count']
    if repo['language']:
        total_languages[repo['language']] += 1
    print (f"{repo['name']}: {repo['stargazers_count']} stars, {repo['language']}")

print (f"Total stars: {total_stars}")
print ("Top languages:")
for language, count in total_languages.most_common(3):
    print (f"  {language}: {count}")
