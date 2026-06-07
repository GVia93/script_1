import argparse
import logging
import sys
from pathlib import Path

from print_engine import print_pdf, PrinterNotFoundError, SumatraNotFoundError, PDFPrintError
from excel_reader import load_print_jobs_from_excel
from file_finder import find_pdf_file


def setup_logging(log_to_file: bool = False, log_file: str = "pdf_printer.log"):
    """Настройка логирования: консоль + опционально файл."""
    logger = logging.getLogger("PDFPrinter")
    logger.setLevel(logging.DEBUG)

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    # Консольный handler
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    logger.addHandler(console)

    if log_to_file:
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def main():
    parser = argparse.ArgumentParser(description="Печать PDF-этикеток по списку из Excel")
    parser.add_argument("--excel", default="pdf_list.xlsx", help="Путь к Excel-файлу")
    parser.add_argument("--printer", default="Xprinter XP-410B", help="Имя принтера в системе")
    parser.add_argument("--search-dir", default="my_pdfs", help="Папка с PDF-файлами")
    parser.add_argument("--orientation", default=2, choices=["portrait", "landscape"])
    parser.add_argument("--paper-width", default="60mm", help="Ширина бумаги (например, 30mm, 4in)")
    parser.add_argument("--paper-height", default="40mm", help="Высота бумаги")
    parser.add_argument("--scale-mode", default="shrink", choices=["fit", "none", "shrink"], help="Масштабирование")
    parser.add_argument("--timeout", type=int, default=60, help="Таймаут на печать одного PDF (сек)")
    parser.add_argument("--sumatra-exe", help="Путь к SumatraPDF.exe (если не указан, ищется автоматически)")
    parser.add_argument("--log-file", action="store_true", help="Записывать лог в файл pdf_printer.log")
    parser.add_argument("--dry-run", action="store_true", help="Только показать, что будет напечатано, без реальной печати")

    args = parser.parse_args()

    logger = setup_logging(log_to_file=args.log_file)

    logger.info("=== Запуск печати этикеток ===")
    logger.info(f"Параметры: принтер='{args.printer}', ориентация={args.orientation}, "
                f"бумага={args.paper_width}x{args.paper_height}, таймаут={args.timeout}с")

    try:
        jobs = load_print_jobs_from_excel(
            args.excel,
            col_filename="Имя PDF файла",
            col_copies="Шт"
        )
        logger.info(f"Загружено заданий: {len(jobs)}")
    except Exception as e:
        logger.error(f"Ошибка чтения Excel: {e}")
        sys.exit(1)

    if args.dry_run:
        logger.info("Режим DRY RUN – печать не выполняется")
        for pdf_name, copies in jobs:
            try:
                pdf_path = find_pdf_file(pdf_name, search_dir=args.search_dir)
                logger.info(f"[dry-run] Напечатал бы {pdf_path} ({copies} копий)")
            except Exception as e:
                logger.error(f"[dry-run] Ошибка для '{pdf_name}': {e}")
        logger.info("Dry-run завершён")
        return

    # Реальная печать
    success_count = 0
    for pdf_name, copies in jobs:
        try:
            pdf_path = find_pdf_file(pdf_name, search_dir=args.search_dir)
            print_pdf(
                pdf_path=str(pdf_path),
                printer_name=args.printer,
                copies=copies,
                orientation=args.orientation,
                paper_width=args.paper_width,
                paper_height=args.paper_height,
                scale_mode=args.scale_mode,
                sumatra_exe=args.sumatra_exe,
                timeout=args.timeout,
            )
            success_count += 1
        except FileNotFoundError as e:
            logger.error(f"Пропускаем '{pdf_name}': {e}")
        except PrinterNotFoundError as e:
            logger.error(f"Печать '{pdf_name}' невозможна: {e}")
        except SumatraNotFoundError as e:
            logger.error(f"Ошибка SumatraPDF для '{pdf_name}': {e}")
        except PDFPrintError as e:
            logger.error(f"Ошибка печати '{pdf_name}': {e}")
        except Exception as e:
            logger.exception(f"Неожиданная ошибка при обработке '{pdf_name}': {e}")

    logger.info(f"Обработка завершена. Успешно напечатано: {success_count} из {len(jobs)}")


if __name__ == "__main__":
    main()