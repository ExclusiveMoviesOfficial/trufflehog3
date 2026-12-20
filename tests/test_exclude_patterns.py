"""The three pattern forms that used to exclude nothing, each against a path with a slash in it.

Upstream matched with Path.full_match, where * does not cross a directory separator: tests/* never
reached tests/data/trufflehog.json and *.py never matched an absolute path, so an operator's exclude
was silently inert while the docs and the doctests said otherwise. These assert the documented meaning
instead, and they are plain tests rather than doctests because a doctest is what rotted here.
"""

from trufflehog3.source import _match


def test_a_directory_pattern_reaches_files_below_it():
    """tests/* must exclude a file one level further down, which is the form an operator writes."""
    assert _match("tests/data/trufflehog.json", ["tests/*"]) == "tests/*"


def test_a_suffix_pattern_matches_an_absolute_path():
    """*.py must match a file wherever it lives, including an absolute path."""
    assert _match("/path/to/code.py", ["*.py"]) == "*.py"


def test_the_double_star_form_keeps_working():
    """tests/**/* was the form that did work before; it must not lose its meaning."""
    assert _match("tests/data/trufflehog.json", ["tests/**/*"]) == "tests/**/*"


def test_a_pattern_does_not_match_a_path_outside_it():
    """Widening the matcher must not make every pattern match every path."""
    assert _match("src/deep/nested/code.py", ["tests/*"]) is None
    assert _match("README.md", ["*.py"]) is None
