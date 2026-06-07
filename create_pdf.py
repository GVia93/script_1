from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from openpyxl import Workbook
from openpyxl.styles import Font
import os
from datetime import datetime


def create_pdf_files(count, output_dir="pdf_output", filename_prefix="label"):
    """
    Создаёт указанное количество PDF-этикеток.
    Каждая этикетка получает уникальные артикул и наименование.
    """
    os.makedirs(output_dir, exist_ok=True)

    label_width = 40 * mm
    label_height = 60 * mm
    margin = 1 * mm
    x = margin + 1*mm
    y_start = label_height - margin - 2*mm

    created_files = []

    # Пример разных данных для этикеток
    products = [
        {"article": "AB-001", "name": "Болт М6", "desc": "Оцинк."},
        {"article": "AB-002", "name": "Гайка М8", "desc": "Нерж."},
        {"article": "AB-003", "name": "Шайба 10", "desc": "Чёрн."},
    ]
    # Если count больше, чем продуктов, можно зациклить или дополнить
    # Здесь просто ограничимся первыми count элементами
    products = products[:count]

    for i, prod in enumerate(products, start=1):
        filename = f"{filename_prefix}_{i}.pdf"
        filepath = os.path.join(output_dir, filename)

        c = canvas.Canvas(filepath, pagesize=(label_width, label_height))

        # Рамка
        c.rect(margin, margin,
               label_width - 2*margin,
               label_height - 2*margin,
               stroke=1, fill=0)

        c.setFont("Helvetica", 6)

        c.drawString(x, y_start, f"Этикетка №{i}")
        c.drawString(x, y_start - 3*mm, f"{prod['name']}")
        c.drawString(x, y_start - 6*mm, f"Арт: {prod['article']}")
        c.drawString(x, y_start - 9*mm, f"{prod['desc']}")
        c.drawString(x, y_start - 12*mm, f"Дата: {datetime.now().strftime('%d.%m.%Y')}")

        c.save()
        print(f"Создана этикетка: {filepath}")
        created_files.append(filename)

    return created_files


def create_excel_with_pdf_list(pdf_files, excel_filename="pdf_list.xlsx"):
    """
    Создает Excel файл со списком PDF файлов.

    Args:
        pdf_files (list): Список имен PDF файлов
        excel_filename (str): Имя создаваемого Excel файла
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "Список PDF файлов"

    # Добавляем заголовки
    ws['A1'] = "Имя PDF файла"
    ws['B1'] = "Шт"

    # Делаем заголовки жирным шрифтом
    ws['A1'].font = ws['B1'].font = Font(bold=True)

    # Заполняем данные
    for i, pdf_name in enumerate(pdf_files, start=1):
        ws[f'A{i + 1}'] = pdf_name

    # Сохраняем Excel файл
    wb.save(excel_filename)
    print(f"\nСоздан Excel файл: {excel_filename}")
    print(f"В файл добавлено {len(pdf_files)} записей о PDF документах")


def create_pdf_and_excel(count, pdf_output_dir="pdf_output",
                         pdf_prefix="document",
                         excel_filename="pdf_list.xlsx"):
    """
    Создает PDF файлы и Excel файл со списком созданных PDF.

    Args:
        count (int): Количество создаваемых PDF файлов
        pdf_output_dir (str): Директория для PDF файлов
        pdf_prefix (str): Префикс имени PDF файлов
        excel_filename (str): Имя Excel файла со списком
    """
    # Создаем PDF файлы и получаем их список
    pdf_files = create_pdf_files(count, pdf_output_dir, pdf_prefix)

    # Создаем Excel файл со списком PDF
    create_excel_with_pdf_list(pdf_files, excel_filename)

    print(f"\n✅ Готово! Создано {count} PDF файлов в папке '{pdf_output_dir}'")
    print(f"✅ Создан Excel файл '{excel_filename}' со списком всех PDF")


if __name__ == "__main__":
    # Вариант 1: Создать 3 PDF и Excel со списком
    create_pdf_and_excel(3, "my_pdfs", "report")