# github-dashboard
provides of a summary of any provided username's repos

## Setup
Needs Python 3. 
Open the following in a terminal:

```bash
git clone https://github.com/AndrewOptimizes/github-dashboard.git
cd github-dashboard
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

##  Add your GitHub Token
1. Go to https://github.com/
2. Click your profile icon on upper right and then click Settings
3. Click Developer Settings on left sidebar
4. Click Credentials -> Fine-grained tokens 
5. Click "Generate new token" button
6. Fill in the following settings:
    - Token name: {any name is fine, recommend github-dashboard}
    - expiration: 30 days
    - Repository Access: public repos read-only
7. Click "Generate token" button at the bottom
8. Copy generated token 

Create a file named `.env` next to gh.py in the same opened folder (github-dashboard). 

NOTE: .env is in .gitignore, so git ignores it; never `git add` it

Write the following in the file (no spaces) and make sure to save.
```bash
GITHUB_TOKEN=<token>
```


## How to run
$ indicates the input command into the terminal
```bash
$ python gh.py <username>

<username> has 3 public repos and 0 followers.
Bio: None
Repos:
expense-tracker: 0 stars, Python
github-dashboard: 0 stars, Python
plate-diary: 0 stars, CSS
Total stars: 0
Top languages:
  Python: 2
  CSS: 1
```

if something goes wrong, you'll see one of these:

- `Error: no GITHUB_TOKEN found in .env file`: create the .env file and add the GITHUB_TOKEN

- `Error: Github took too long to answer.`: There is an issue on Github side. Please try again later
       
- `Error: can't reach Github. Check your internet`: Make sure wifi is turned on or connected via ethernet

- `Error: user {username} not found`: Correct the spelling or insert the correct username that exists

- `Error: GitHub rejected your token`: Copy the exact token into .env or regenerate a new one 

- `Error: API rate limit exceeded, please try again in 1 hour`: You have used up 5000 API calls limit and need to wait 1 hour before trying again


