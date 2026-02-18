import json
from unittest.mock import patch, Mock
from main import get_github_repos_and_commits


def mock_response(status_code, body):
    m = Mock()
    m.status_code = status_code
    m.text = json.dumps(body)
    return m


@patch('main.requests.get')
def test_valid_user_returns_list(mock_get):
    mock_get.side_effect = [
        mock_response(200, [{"name": "hellogitworld"}]),
        mock_response(200, [{"sha": "commit"}] * 30)
    ]
    assert isinstance(get_github_repos_and_commits("richkempinski"), list)


@patch('main.requests.get')
def test_hellogitworld_repo_present(mock_get):
    mock_get.side_effect = [
        mock_response(200, [{"name": "hellogitworld"}]),
        mock_response(200, [{"sha": "commit"}] * 30)
    ]
    result = get_github_repos_and_commits("richkempinski")
    assert "hellogitworld" in [repo for repo, _ in result]


@patch('main.requests.get')
def test_hellogitworld_commit_count(mock_get):
    mock_get.side_effect = [
        mock_response(200, [{"name": "hellogitworld"}]),
        mock_response(200, [{"sha": "commit"}] * 30)
    ]
    result = get_github_repos_and_commits("richkempinski")
    assert dict(result)["hellogitworld"] == 30


@patch('main.requests.get')
def test_invalid_user_returns_none(mock_get):
    mock_get.side_effect = [mock_response(404, {})]
    assert get_github_repos_and_commits("this_user_does_not_exist_xyzxyz123") is None


# This test was only practical to add with mocking as I would have needed a reliably empty
# GitHub user to test against.
@patch('main.requests.get')
def test_empty_repo_list(mock_get):
    mock_get.side_effect = [mock_response(200, [])]
    assert get_github_repos_and_commits("emptyuser") == []


# This test was also only practical to add with mocking. It's not possible to reliably
# trigger a commit fetch failure (e.g. 403) against the real GitHub API in a unit test.
@patch('main.requests.get')
def test_commit_fetch_failure_returns_none_count(mock_get):
    mock_get.side_effect = [
        mock_response(200, [{"name": "somerepo"}]),
        mock_response(403, {})
    ]
    assert get_github_repos_and_commits("someuser") == [("somerepo", None)]