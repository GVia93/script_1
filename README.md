# PDF Print Manager для термопринтера Xprinter

Скрипт для пакетной печати PDF-этикеток на термопринтере (например, Xprinter XP-410B) по списку из Excel.  
Поддерживается автоматический поиск PDF-файлов, настройка размера бумаги, количества копий, ориентации и масштабирования.  
В качестве движка печати используется **SumatraPDF** (легковесный, без GUI, отлично подходит для автоматизации).

---

4. Создайте виртуальное окружение (рекомендуется)
cmd
python -m venv .venv
Активируйте его:

CMD: .venv\Scripts\activate.bat

PowerShell: .venv\Scripts\Activate.ps1 (если политика выполнения запрещает, выполните Set-ExecutionPolicy RemoteSigned -Scope CurrentUser один раз)

5. Установите зависимости
cmd
pip install -r requirements.txt
6. Поместите SumatraPDF.exe
Скачайте SumatraPDF (портативную версию) и положите SumatraPDF.exe в корень проекта (рядом с main.py).

7. Подготовьте данные
Создайте папку my_pdfs и положите туда ваши PDF-файлы.

Создайте файл pdf_list.xlsx с листом "Список PDF файлов" и колонками Имя PDF файла / Шт (как указано выше).

8. Запустите печать
cmd
python main.py --printer "Xprinter XP-410B" --force-loop-copies
Если имя принтера содержит пробелы, обязательно заключайте его в двойные кавычки.

9. (Опционально) Создайте BAT-файл для быстрого запуска
Создайте в папке проекта файл print_labels.bat со следующим содержимым:

bat
@echo off
cd /d "C:\Users\viach\Documents\Python\script_1"
.venv\Scripts\activate && python main.py --printer "Xprinter XP-410B" --force-loop-copies --log-file
pause
Теперь для запуска достаточно дважды кликнуть по print_labels.bat.

Возможности
📄 Чтение заданий из Excel: имя PDF-файла → количество копий.

🔍 Поиск PDF в заданной папке (с поддержкой вложенных папок, регистронезависимый, автоматическое добавление .pdf).

🖨️ Печать через SumatraPDF с параметрами:

размер бумаги (по умолчанию 60×40 мм)

масштабирование (fit, shrink, none)

ориентация (portrait / landscape)

таймаут операции

🔁 Принудительная печать каждой копии отдельным заданием (если принтер не поддерживает параметр copies).

📝 Подробное логирование (консоль + опционально файл).

🧪 Режим dry-run (только вывод команд без печати).

🛠️ Вспомогательные утилиты:

создание тестовых PDF-этикеток и Excel‑списка

поворот PDF на 180° (in‑place)

получение информации о возможностях принтера через Win32 API

Установка зависимостей (альтернативный ручной способ)
Если вы не используете requirements.txt:

bash
pip install pandas openpyxl reportlab pypdf pywin32
Использование (подробнее)
Базовый запуск
bash
python main.py --printer "Xprinter XP-410B"
Все доступные аргументы
Аргумент	По умолчанию	Описание
--excel	pdf_list.xlsx	Путь к Excel-файлу
--printer	обязателен	Имя принтера в системе
--search-dir	my_pdfs	Папка с PDF
--orientation	portrait	portrait или landscape
--paper-width	60mm	Ширина бумаги (например, 58mm, 4in)
--paper-height	40mm	Высота бумаги
--scale-mode	shrink	fit / shrink / none
--timeout	60	Таймаут на печать одного PDF (сек)
--sumatra-exe	(авто-поиск)	Путь к SumatraPDF.exe
--log-file	false	Сохранять лог в pdf_printer.log
--dry-run	false	Только показать, что будет напечатано
--force-loop-copies	false	Печатать каждую копию отдельным вызовом (если принтер не поддерживает copies=N)
Важно: Для принтера Xprinter XP-410B настоятельно рекомендуется использовать --force-loop-copies, так как он игнорирует параметр copies SumatraPDF.

Пример для Xprinter XP-410B (60×40 мм, каждая копия отдельным заданием)
bash
python main.py --printer "Xprinter XP-410B" \
               --paper-width 60mm \
               --paper-height 40mm \
               --force-loop-copies
Вспомогательные скрипты
create_pdf.py – генерация тестовых этикеток
Создаёт указанное количество PDF-этикеток (размер 40×60 мм) и одновременно формирует pdf_list.xlsx с их именами.

bash
python create_pdf.py
По умолчанию создаётся 3 файла report_1.pdf, report_2.pdf, report_3.pdf в папке my_pdfs.
Можно изменить количество и префикс внутри скрипта (функция create_pdf_and_excel).

rotate_pdf.py – поворот всех PDF на 180°
Если этикетка напечаталась вверх ногами, можно повернуть все PDF в папке my_pdfs:

bash
python rotate_pdf.py
Файлы перезаписываются на месте.

get_printer.py – информация о принтере
Показывает базовую информацию, поддерживаемые форматы бумаги, лотки, разрешения и текущие настройки DEVMODE.

bash
python get_printer.py
Пригодится, чтобы узнать точное имя принтера или доступные размеры бумаги.
