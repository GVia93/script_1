import os
from pypdf import PdfReader, PdfWriter


def rotate_pdf_inplace(file_path: str) -> None:
    """Поворачивает все страницы PDF-файла и сохраняет в тот же файл."""
    reader = PdfReader(file_path)
    writer = PdfWriter()

    for page in reader.pages:
        page.rotate(180)  # 90° против часовой стрелки = влево
        writer.add_page(page)

    # Перезаписываем исходный файл
    with open(file_path, 'wb') as f:
        writer.write(f)


def rotate_all_pdfs_in_folder(folder_path: str) -> None:
    """Находит все PDF в папке и поворачивает их на месте."""
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(".pdf"):
            full_path = os.path.join(folder_path, filename)
            print(f"Поворачиваю и сохраняю: {filename}")
            rotate_pdf_inplace(full_path)
    print("Все файлы обработаны.")


if __name__ == "__main__":
    # Запуск для папки 'my_pdfs'
    rotate_all_pdfs_in_folder("my_pdfs")
