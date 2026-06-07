from pathlib import Path
from typing import List


def find_pdf_file(
    target_filename: str,
    search_dir: str = "my_pdfs",
    case_sensitive: bool = False
) -> Path:
    """
    Ищет PDF-файл в папке search_dir.
    Если не найден с точным именем, пробует добавить .pdf.
    Возвращает первый найденный путь.
    """
    search_path = Path(search_dir).resolve()
    if not search_path.is_dir():
        raise FileNotFoundError(f"Папка для поиска не существует: {search_dir}")

    # Сначала ищем точное совпадение имени (с учётом расширения)
    found = [p for p in search_path.rglob("*") if p.is_file() and p.name == target_filename]
    if not found:
        # Если имя без .pdf – пробуем добавить
        if not target_filename.lower().endswith('.pdf'):
            pdf_name = target_filename + '.pdf'
            found = [p for p in search_path.rglob("*") if p.is_file() and p.name == pdf_name]

    if not found and not case_sensitive:
        # Регистронезависимый поиск
        target_lower = target_filename.lower()
        found = [
            p for p in search_path.rglob("*")
            if p.is_file() and p.name.lower() == target_lower
        ]
        if not found and not target_filename.lower().endswith('.pdf'):
            target_lower_pdf = target_filename.lower() + '.pdf'
            found = [
                p for p in search_path.rglob("*")
                if p.is_file() and p.name.lower() == target_lower_pdf
            ]

    if not found:
        raise FileNotFoundError(f"Файл '{target_filename}' не найден в папке '{search_dir}'")

    if len(found) > 1:
        # Логирование предупреждения (логи будут в main, поэтому просто print)
        print(f"Предупреждение: найдено несколько копий '{target_filename}': {found}. Использую первый.")

    return found[0]