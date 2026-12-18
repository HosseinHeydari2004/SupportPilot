import pytest
from src.rag.loaders.txt import TxtLoader


def test_load_valid_txt(tmp_path):
    file_path = tmp_path / "faq.txt"
    expected_text = "SupportPilot customer support"

    file_path.write_text(
        expected_text,
        encoding="utf-8"
    )

    loader = TxtLoader()
    documents = loader.load(file_path)

    assert len(documents) == 1
    assert documents[0].page_content == expected_text

    assert documents[0].metadata["source"] == str(file_path)
    assert documents[0].metadata["file_name"] == "faq.txt"


def test_file_not_found():
    loader = TxtLoader()

    with pytest.raises(FileNotFoundError):
        loader.load("missing.txt")


def test_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    loader = TxtLoader()

    with pytest.raises(ValueError):
        loader.load(file_path)
