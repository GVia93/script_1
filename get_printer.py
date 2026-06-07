import win32print
import win32con


def GetPrinterCapabilities(printer_name=None):
    """
    Получает поддерживаемые возможности принтера (DeviceCapabilities).

    Args:
        printer_name: Имя принтера (по умолчанию - принтер по умолчанию).

    Returns:
        Словарь с поддерживаемыми возможностями принтера.
    """
    if printer_name is None:
        printer_name = win32print.GetDefaultPrinter()
        print(f"Выбран принтер по умолчанию: {printer_name}")

    capabilities = {}
    try:
        # Сначала нужно получить DEVMODE
        printer_handle = win32print.OpenPrinter(printer_name)
        printer_info = win32print.GetPrinter(printer_handle, 2)
        devmode = printer_info['pDevMode']
        win32print.ClosePrinter(printer_handle)

        capabilities['paper_formats'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_PAPERNAMES)
        capabilities['paper_sizes'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_PAPERSIZE)
        capabilities['resolutions'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_ENUMRESOLUTIONS)
        capabilities['bins'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_BINNAMES)
        capabilities['media_ready'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_MEDIAREADY)
        capabilities['personality'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_PERSONALITY)
        capabilities['min_paper_size'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_MINEXTENT)
        capabilities['max_paper_size'] = win32print.DeviceCapabilities(
            printer_name, devmode.DeviceName, win32con.DC_MAXEXTENT)

        return capabilities

    except Exception as e:
        print(f"Ошибка при получении возможностей принтера '{printer_name}': {e}")
        return None


def GetPrinterInfo(printer_name=None):
    """
    Получает базовую информацию о принтере.

    Args:
        printer_name: Имя принтера (по умолчанию - принтер по умолчанию).

    Returns:
        Словарь с информацией о принтере (PRINTER_INFO_2) или None в случае ошибки.
    """
    if printer_name is None:
        printer_name = win32print.GetDefaultPrinter()
        print(f"Выбран принтер по умолчанию: {printer_name}")

    printer_handle = None
    try:
        # Открываем принтер для получения дескриптора
        printer_handle = win32print.OpenPrinter(printer_name)
        # Запрашиваем информацию об уровне 2
        printer_info = win32print.GetPrinter(printer_handle, 2)

        # Извлекаем наиболее важные поля
        result = {
            'attributes': printer_info.get('Attributes'),
            'comment': printer_info.get('Comment'),
            'datatype': printer_info.get('Datatype'),
            'default_priority': printer_info.get('DefaultPriority'),
            'driver_name': printer_info.get('DriverName'),
            'location': printer_info.get('Location'),
            'name': printer_info['pPrinterName'],
            'parameters': printer_info.get('Parameters'),
            'port_name': printer_info.get('PortName'),
            'priority': printer_info.get('Priority'),
            'processor': printer_info.get('PrintProcessor'),
            'print_status': printer_info.get('Status'),
            'server_name': printer_info.get('ServerName'),
            'share_name': printer_info.get('ShareName'),
            'start_time': printer_info.get('StartTime'),
            'until_time': printer_info.get('UntilTime')
        }
        return result

    except Exception as e:
        print(f"Ошибка при получении информации о принтере '{printer_name}': {e}")
        return None
    finally:
        if printer_handle:
            win32print.ClosePrinter(printer_handle)


def GetPrinterDevMode(printer_name=None):
    """
    Получает структуру DEVMODE принтера для доступа к точным настройкам.

    Args:
        printer_name: Имя принтера (по умолчанию - принтер по умолчанию).

    Returns:
        Объект DEVMODE принтера или None в случае ошибки.
    """
    if printer_name is None:
        printer_name = win32print.GetDefaultPrinter()
        print(f"Выбран принтер по умолчанию: {printer_name}")

    printer_handle = None
    try:
        printer_handle = win32print.OpenPrinter(printer_name)
        printer_info = win32print.GetPrinter(printer_handle, 2)
        devmode = printer_info['pDevMode']

        # Вывод основных настроек для наглядности
        print(f"Размер бумаги: {getattr(devmode, 'PaperSize', 'N/A')}")
        print(f"Ширина бумаги: {getattr(devmode, 'PaperWidth', 'N/A')}")
        print(f"Высота бумаги: {getattr(devmode, 'PaperLength', 'N/A')}")
        print(f"Ориентация: {getattr(devmode, 'Orientation', 'N/A')}")
        print(f"Качество печати: {getattr(devmode, 'PrintQuality', 'N/A')}")
        print(f"Копии: {getattr(devmode, 'Copies', 'N/A')}")
        print(f"Источник бумаги (лоток): {getattr(devmode, 'DefaultSource', 'N/A')}")

        return devmode

    except Exception as e:
        print(f"Ошибка при получении DEVMODE для '{printer_name}': {e}")
        return None
    finally:
        if printer_handle:
            win32print.ClosePrinter(printer_handle)


if __name__ == "__main__":
    printer_name = "Xprinter XP-410B"
    # 1. Получаем базовую информацию
    info = GetPrinterInfo(printer_name)
    if info:
        print("=== БАЗОВАЯ ИНФОРМАЦИЯ О ПРИНТЕРЕ ===")
        print(f"Имя: {info['name']}")
        print(f"Драйвер: {info['driver_name']}")
        print(f"Порт: {info['port_name']}")
        print(f"Статус: {info['print_status']}")
        print(f"Местоположение: {info['location']}")
        print(f"Комментарий: {info['comment']}")
        print(f"Атрибуты: {info['attributes']}")

    # 2. Получаем поддерживаемые возможности
    caps = GetPrinterCapabilities(printer_name)
    if caps:
        print("\n=== ПОДДЕРЖИВАЕМЫЕ ВОЗМОЖНОСТИ ===")
        if caps['paper_formats']:
            print(f"Форматы бумаги: {', '.join(caps['paper_formats'])}")
        if caps['bins']:
            print(f"Лотки: {', '.join(caps['bins'])}")
        if caps['resolutions']:
            print(f"Разрешения: {caps['resolutions']}")
        if caps['media_ready']:
            print(f"Готовая бумага: {', '.join(caps['media_ready'])}")
        if caps['personality']:
            print(f"Personality: {', '.join(caps['personality'])}")

    # 3. Получаем текущие настройки
    devmode = GetPrinterDevMode(printer_name)