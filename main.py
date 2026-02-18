# Tracy Chiappari
# SSW567 - HW03: GitHub API
# Feb 18, 2026

import requests
import json

def get_github_repos_and_commits(github_user_id):
    repos_url = f"https://api.github.com/users/{github_user_id}/repos"
    response = requests.get(repos_url)

    if response.status_code != 200:
        return None

    repos = json.loads(response.text)
    results = []

    for repo in repos:
        repo_name = repo["name"]
        commits_url = f"https://api.github.com/repos/{github_user_id}/{repo_name}/commits"
        commits_response = requests.get(commits_url)

        if commits_response.status_code == 200:
            num_commits = len(json.loads(commits_response.text))
        else:
            num_commits = None

        results.append((repo_name, num_commits))

    return results


if __name__ == "__main__":
    results = get_github_repos_and_commits("richkempinski")

    if results is None:
        print("User not found or request failed.")
    else:
        for repo_name, num_commits in results:
            if num_commits is None:
                print(f"Repo: {repo_name} Number of commits: Error")
            else:
                print(f"Repo: {repo_name} Number of commits: {num_commits}")
