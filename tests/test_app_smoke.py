from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parent.parent / "app.py")


def test_app_renders_all_three_tabs_without_credentials():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception
    assert at.title[0].value == "Graph RAG for Medicine"
    assert [t.label for t in at.tabs] == ["1. Search Articles", "2. Refine Terms", "3. Filter & Summarize"]
