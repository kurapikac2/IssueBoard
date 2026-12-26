from helpers import make_issue


def test_paging_after_unicode_filter_with_literal_wildcards(signed_in, project):
    url = f"/api/projects/{project['id']}/issues"
    for title in ["Другой", "Статус 5%", "Статус 50", "СТАТУС 5% второй"]:
        make_issue(signed_in, project, title=title)

    query = {"q": "статус 5%", "limit": 1, "sort": "asc"}
    first = signed_in.get(url, params=query).json()
    second = signed_in.get(url, params={**query, "offset": 1}).json()
    assert [item["title"] for item in first + second] == ["Статус 5%", "СТАТУС 5% второй"]
    assert signed_in.get(url, params={**query, "offset": 2}).json() == []
    assert len(signed_in.get(url).json()) == 4
    for invalid in [{"limit": 0}, {"limit": 101}, {"offset": -1}]:
        assert signed_in.get(url, params=invalid).status_code == 422
