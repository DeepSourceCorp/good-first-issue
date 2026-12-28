"""Regression tests for GitHub repository URL parsing."""

import unittest

from gfi.populate import parse_github_url


class TestParseGithubUrl(unittest.TestCase):
    def test_accepts_supported_hosts_and_schemes(self):
        expected = {"owner": "DeepSourceCorp", "name": "good-first-issue"}
        self.assertEqual(parse_github_url("github.com/DeepSourceCorp/good-first-issue"), expected)
        self.assertEqual(parse_github_url("https://github.com/DeepSourceCorp/good-first-issue"), expected)
        self.assertEqual(parse_github_url("http://www.github.com/DeepSourceCorp/good-first-issue/"), expected)

    def test_rejects_lookalike_hosts_and_path_matches(self):
        for value in (
            "https://evilgithub.com/acme/widget",
            "https://notgithub.com/acme/widget",
            "https://githubXcom/acme/widget",
            "https://example.com/github.com/acme/widget",
        ):
            with self.subTest(value=value):
                self.assertEqual(parse_github_url(value), {})

    def test_rejects_non_http_schemes_and_incomplete_paths(self):
        for value in (
            "ftp://github.com/acme/widget",
            "github.com/acme",
            "https://github.com/acme/widget/issues/1",
            "https://github.com/acme/widget?tab=readme",
        ):
            with self.subTest(value=value):
                self.assertEqual(parse_github_url(value), {})


if __name__ == "__main__":
    unittest.main()
