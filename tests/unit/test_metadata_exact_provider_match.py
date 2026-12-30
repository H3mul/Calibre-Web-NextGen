# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""A provider's exact match is accepted although the titles differ."""
from types import SimpleNamespace as NS

import pytest

import cps.metadata_helper as m

pytestmark = pytest.mark.unit

FILE_NAME = "Diletant 012027 kinoknight"


def _issue(score, number=133, **extra):
    return NS(title=f"Дилетант №{number}. Январь 2027", authors=["Дилетант"], identifiers={},
              confidence_score=score, match_reason="issue 2027-01", **extra)


def test_exact_match_is_accepted_under_another_title():
    right = _issue(1.0)
    assert m._select_metadata_result([_issue(None, 132), right], None, book_title=FILE_NAME, book_authors=[]) is right


@pytest.mark.parametrize("score", [None, 0.0, 0.99])
def test_anything_less_still_goes_through_the_title_check(score):
    assert m._select_metadata_result([_issue(score)], None, book_title=FILE_NAME, book_authors=[]) is None


def test_two_exact_matches_are_not_trusted():
    assert m._select_metadata_result(
        [_issue(1.0), _issue(1.0, 132)], None, book_title=FILE_NAME, book_authors=[]) is None


def test_the_books_isbn_still_wins():
    by_isbn = NS(title="Dune", authors=[], identifiers={"isbn": "9780441172719"})
    assert m._select_metadata_result(
        [_issue(1.0), by_isbn], "9780441172719", book_title="Dune", book_authors=[]) is by_isbn
