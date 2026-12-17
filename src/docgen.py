"""Модуль автоматической генерации документации из Python-кода."""

import ast
from pathlib import Path


class DocGenerator:
    """Генератор Markdown-документации из docstring."""

    def __init__(self, source_dir: str):
        self.source_dir = Path(source_dir)
        self.output_lines: list[str] = []

    def parse_file(self, filepath: Path) -> dict | None:
        """Парсит один Python-файл и возвращает метаданные."""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                tree = ast.parse(f.read())
        except (SyntaxError, UnicodeDecodeError) as e:
            print(f"[WARN] Ошибка чтения {filepath}: {e}")
            return None

        items = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                docstring = ast.get_docstring(node) or "Нет описания"
                items.append(
                    {
                        "type": (
                            "class" if isinstance(node, ast.ClassDef) else "function"
                        ),
                        "name": node.name,
                        "doc": docstring,
                    }
                )
        return {"file": filepath.name, "items": items} if items else None

    def generate(self, output_path: str = "output.md") -> None:
        """Генерирует итоговый Markdown-файл."""
        self.output_lines = ["# Документация модуля\n"]
        for py_file in sorted(self.source_dir.glob("*.py")):
            data = self.parse_file(py_file)
            if not data:
                continue
            self.output_lines.append(f"\n## {data['file']}\n")
            for item in data["items"]:
                prefix = "Класс" if item["type"] == "class" else "Функция"
                self.output_lines.append(f"### {prefix} `{item['name']}`\n")
                self.output_lines.append(f"{item['doc']}\n")

        with open(output_path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.output_lines))
        print(f"[OK] Документация сохранена в {output_path}")
