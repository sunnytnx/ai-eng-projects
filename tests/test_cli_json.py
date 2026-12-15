import json

from ai_eng_hub.cli import main


def test_cli_summary_json_and_list_year(capsys) -> None:
    assert main(["summary", "--format", "json"]) == 0
    snap = json.loads(capsys.readouterr().out)
    assert snap["projects_count"] == 22

    assert main(["list", "--year", "2025"]) == 0
    items = json.loads(capsys.readouterr().out)
    assert len(items) == 8
