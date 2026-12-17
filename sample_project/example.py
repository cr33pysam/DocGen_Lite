"""Пример учебного модуля для демонстрации работы DocGen-Lite."""


def calculate_average(numbers: list[float]) -> float:
    """Вычисляет среднее арифметическое списка чисел.

    Args:
        numbers: Список числовых значений.

    Returns:
        Среднее значение или 0.0, если список пуст.
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


class StudentReport:
    """Класс для формирования отчёта по успеваемости студента."""

    def __init__(self, name: str, grades: list[int]):
        """Инициализация отчёта.

        Args:
            name: ФИО студента.
            grades: Список оценок.
        """
        self.name = name
        self.grades = grades

    def get_status(self) -> str:
        """Определяет статус студента на основе среднего балла.

        Returns:
            Строка 'Успевающий' или 'Неуспевающий'.
        """
        avg = calculate_average(self.grades)
        return "Успевающий" if avg >= 3.5 else "Неуспевающий"