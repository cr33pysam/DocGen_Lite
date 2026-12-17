"""Точка входа CLI для DocGen-Lite."""

import argparse
from docgen import DocGenerator


def main():
    """Точка входа CLI: парсинг аргументов и запуск генератора."""
    parser = argparse.ArgumentParser(
        description="Генератор документации из Python-кода"
    )
    parser.add_argument("source", help="Путь к директории с .py файлами")
    parser.add_argument(
        "-o", "--output", default="output.md", help="Имя выходного файла"
    )
    args = parser.parse_args()

    generator = DocGenerator(args.source)
    generator.generate(args.output)


if __name__ == "__main__":
    main()
