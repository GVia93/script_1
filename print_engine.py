import subprocess
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger("PDFPrinter")


class PDFPrintError(Exception):
    pass


class PrinterNotFoundError(PDFPrintError):
    pass


class SumatraNotFoundError(PDFPrintError):
    pass


def find_sumatra_exe(sumatra_exe: Optional[str] = None) -> str:
    """Находит путь к SumatraPDF.exe, если не передан явно."""
    if sumatra_exe is not None:
        path = Path(sumatra_exe)
        if path.is_file():
            return str(path)
        raise SumatraNotFoundError(f"SumatraPDF.exe не найден по пути: {sumatra_exe}")

    script_dir = Path(__file__).resolve().parent
    candidates = [
        script_dir / "SumatraPDF.exe",
        script_dir / "src" / "sumatra" / "SumatraPDF.exe"
    ]
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)

    raise SumatraNotFoundError(
        "SumatraPDF.exe не найден. Укажите путь --sumatra-exe "
        "или поместите его рядом со скриптом."
    )


def print_pdf(
        pdf_path: str,
        printer_name: str,
        copies: int = 1,
        orientation: int = 2,
        paper_width: str = "60mm",
        paper_height: str = "60mm",
        scale_mode: str = "shrink",
        sumatra_exe: Optional[str] = None,
        timeout: int = 60,
        force_loop_copies: bool = True,  # новый параметр
) -> None:
    pdf_file = Path(pdf_path).resolve()
    if not pdf_file.is_file():
        raise FileNotFoundError(f"PDF-файл не найден: {pdf_path}")

    if copies < 1:
        raise ValueError("Количество копий должно быть >= 1")

    exe_path = find_sumatra_exe(sumatra_exe)

    # Базовые настройки (без copies)
    settings = (
        f"orientation={orientation}, "
        f"paperwidth={paper_width}, paperheight={paper_height}, "
        f"scalemode={scale_mode}"
    )

    # Если не принудительно разбиваем на копии через цикл – добавляем copies в настройки
    if not force_loop_copies and copies > 1:
        settings += f", copies={copies}"
        loop_copies = 1  # одна команда напечатает все копии
    else:
        loop_copies = copies  # будем печатать copies раз по одному экземпляру

    cmd_template = [
        exe_path,
        "-print-to", printer_name,
        "-print-settings", settings,
        str(pdf_file)
    ]

    for i in range(loop_copies):
        # При каждой итерации (кроме первой, если copies в настройках) логгируем
        if loop_copies > 1:
            logger.info(f"Запуск печати (копия {i + 1} из {loop_copies}): {' '.join(cmd_template)}")
        else:
            logger.info(f"Запуск печати: {' '.join(cmd_template)}")

        try:
            result = subprocess.run(cmd_template, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            raise PDFPrintError(f"Таймаут печати ({timeout} сек). Принтер не отвечает или PDF слишком велик.")

        if result.returncode != 0:
            stderr = result.stderr.strip()
            stdout = result.stdout.strip()
            error_msg = stderr or stdout
            logger.error(f"Ошибка печати (код {result.returncode}): {error_msg}")
            if "printer" in error_msg.lower():
                raise PrinterNotFoundError(f"Принтер '{printer_name}' не найден или недоступен. Ошибка: {error_msg}")
            else:
                raise PDFPrintError(f"Не удалось напечатать PDF. Ошибка: {error_msg}")

    logger.info(f"Файл {pdf_file.name} успешно отправлен на печать ({copies} копий).")