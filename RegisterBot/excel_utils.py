import os

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

from config import EXCEL_PATH

HEADERS = ["№", "Telegram ID", "Telefon raqami", "Ismi", "Familiyasi", "Sinfi", "Manzil", "Sana", "Vaqt"]
COLUMN_WIDTHS = [5, 15, 18, 14, 14, 10, 24, 12, 10]


def _ensure_workbook() -> Workbook:
    if os.path.exists(EXCEL_PATH):
        return load_workbook(EXCEL_PATH)
    wb = Workbook()
    # standart bo'sh "Sheet"ni o'chiramiz, o'zimiz sheetlar yaratamiz
    wb.remove(wb.active)
    return wb


def _style_header(ws: Worksheet) -> None:
    for col_num, header in enumerate(HEADERS, start=1):
        cell = ws.cell(row=1, column=col_num, value=header)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(start_color="0B3B2A", end_color="0B3B2A", fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for i, width in enumerate(COLUMN_WIDTHS, start=1):
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.freeze_panes = "A2"


def _get_or_create_sheet(wb: Workbook, name: str) -> Worksheet:
    # Excel sheet nomi 31 belgidan oshmasligi kerak
    safe_name = name[:31]
    if safe_name in wb.sheetnames:
        return wb[safe_name]
    ws = wb.create_sheet(title=safe_name)
    _style_header(ws)
    return ws


def _append_row(ws: Worksheet, row_data: list) -> None:
    next_row = ws.max_row + 1
    row_number = next_row - 1
    ws.cell(row=next_row, column=1, value=row_number)
    for idx, value in enumerate(row_data, start=2):
        ws.cell(row=next_row, column=idx, value=value)


def add_registration(
    telegram_id: int,
    phone: str,
    ism: str,
    familiya: str,
    sinf: str,
    manzil: str,
    reg_date: str,
    reg_time: str,
) -> None:
    """
    Bitta excel faylga (EXCEL_PATH) yangi ro'yxatdan o'tishni 3 xil sheetga yozadi:
      1) "Barchasi"      - barcha ro'yxatdan o'tganlar
      2) "<sana>"        - shu kunda ro'yxatdan o'tganlar (masalan 01.08.2026)
      3) "<sinf>-sinf"   - shu sinfga ro'yxatdan o'tganlar (masalan 3-sinf)
    """
    os.makedirs(os.path.dirname(EXCEL_PATH), exist_ok=True)
    wb = _ensure_workbook()

    row_data = [telegram_id, phone, ism, familiya, f"{sinf}-sinf", manzil, reg_date, reg_time]

    ws_all = _get_or_create_sheet(wb, "Barchasi")
    _append_row(ws_all, row_data)

    ws_date = _get_or_create_sheet(wb, reg_date)
    _append_row(ws_date, row_data)

    ws_class = _get_or_create_sheet(wb, f"{sinf}-sinf")
    _append_row(ws_class, row_data)

    wb.save(EXCEL_PATH)
