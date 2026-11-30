from ai_eng_hub.analytics import counts_by_category, counts_by_year


def test_counts_by_category_and_year() -> None:
    by_year = counts_by_year()
    assert sum(by_year.values()) == 22
    by_cat = counts_by_category()
    assert by_cat["RAG"] >= 3
    assert by_cat["Observability"] >= 3
