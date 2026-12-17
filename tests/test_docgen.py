"""Юнит-тесты для модуля DocGen-Lite."""
import tempfile
from pathlib import Path
from src.docgen import DocGenerator


def test_parse_valid_function(tmp_path):
    f = tmp_path / "sample.py"
    f.write_text('def hello():\n    """Приветствие."""\n    pass', encoding="utf-8")
    gen = DocGenerator(str(tmp_path))
    result = gen.parse_file(f)
    assert result is not None
    assert result["items"][0]["doc"] == "Приветствие."


def test_parse_no_docstring(tmp_path):
    f = tmp_path / "no_doc.py"
    f.write_text("def foo():\n    pass", encoding="utf-8")
    gen = DocGenerator(str(tmp_path))
    result = gen.parse_file(f)
    assert result["items"][0]["doc"] == "Нет описания"


def test_generate_creates_file(tmp_path):
    f = tmp_path / "mod.py"
    f.write_text('def bar():\n    """Тест."""\n    pass', encoding="utf-8")
    out = tmp_path / "out.md"
    gen = DocGenerator(str(tmp_path))
    gen.generate(str(out))
    assert out.exists()
    assert "bar" in out.read_text(encoding="utf-8")