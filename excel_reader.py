import pandas as pd
from typing import List, Tuple


def load_print_jobs_from_excel(
    excel_path: str,
    sheet_name: str = "Список PDF файлов",
    col_filename: str = "Имя PDF файла",
    col_copies: str = "Шт"
) -> List[Tuple[str, int]]:
    """
    Читает Excel и возвращает список (имя_файла, количество_копий).
    """
    df = pd.read_excel(excel_path, sheet_name=sheet_name)

    if col_filename not in df.columns or col_copies not in df.columns:
        raise ValueError(f"В Excel отсутствуют колонки '{col_filename}' или '{col_copies}'")

    df = df.dropna(subset=[col_filename, col_copies])
    df[col_copies] = df[col_copies].astype(int)
    # Отфильтруем нулевые копии
    df = df[df[col_copies] > 0]

    jobs = list(zip(df[col_filename], df[col_copies]))
    return jobs