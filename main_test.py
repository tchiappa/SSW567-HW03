from main import get_github_repos_and_commits

def test_valid_user_returns_list():
    result = get_github_repos_and_commits("richkempinski")
    assert isinstance(result, list)

def test_hellogitworld_repo_present():
    result = get_github_repos_and_commits("richkempinski")
    repo_names = [repo for repo, _ in result]
    assert "hellogitworld" in repo_names

def test_hellogitworld_commit_count():
    result = get_github_repos_and_commits("richkempinski")
    commits = {repo: count for repo, count in result}
    assert commits["hellogitworld"] == 30

def test_invalid_user_returns_none():
    result = get_github_repos_and_commits("this_user_does_not_exist_xyzxyz123")
    assert result is None