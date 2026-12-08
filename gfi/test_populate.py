import pytest
from gfi.populate import parse_github_url


@pytest.mark.parametrize(
    "url,expected",
    [
        ("github.com/DeepSourceCorp/good-first-issue", {"owner": "DeepSourceCorp", "name": "good-first-issue"}),
        ("https://github.com/DeepSourceCorp/good-first-issue", {"owner": "DeepSourceCorp", "name": "good-first-issue"}),
        ("http://github.com/DeepSourceCorp/good-first-issue", {"owner": "DeepSourceCorp", "name": "good-first-issue"}),
        ("https://www.github.com/DeepSourceCorp/good-first-issue", {"owner": "DeepSourceCorp", "name": "good-first-issue"}),
        ("https://evilgithub.com/acme/widget", {}),
        ("https://notgithub.com/acme/widget", {}),
        ("https://githubXcom/acme/widget", {}),
        ("https://example.com/github.com/acme/widget", {}),
        ("github.com/acme", {}),
        ("ftp://github.com/acme/widget", {}),
        ("", {}),
    ],
)
def test_parse_github_url(url, expected):
    assert parse_github_url(url) == expected
