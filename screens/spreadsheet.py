import streamlit as st
import openpyxl
import html

def _col_idx_to_letter(idx: int) -> str:
    """Convert 1-based column index to Excel-style letters (1 -> A, 27 -> AA)."""
    letters = []
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        letters.append(chr(65 + rem))
    return ''.join(reversed(letters))

def show_raw_data(uploaded_file):
    if uploaded_file is None:
        st.info("Upload an .xlsx or .xls file to preview.")
        return

    workbook = openpyxl.load_workbook(uploaded_file, data_only=True)

    for sheet_name in workbook.sheetnames:
        sheet = workbook[sheet_name]
        st.subheader(f"📄 Sheet: {sheet_name}")

        max_row = sheet.max_row
        max_col = sheet.max_column

        col_widths = []
        for c in range(1, max_col + 1):
            max_len = max(
                (len(str(sheet.cell(row=r, column=c).value)) if sheet.cell(row=r, column=c).value else 0)
                for r in range(1, max_row + 1)
            )
            col_widths.append(max(50, min(300, max_len * 8)))  

        html_parts = [
            "<div style='width:100%; overflow:auto; max-height:70vh; border:1px solid #e6e9ef; border-radius:12px; background-color:rgba(255,255,255,0.85); box-shadow:0 1px 3px rgba(0,0,0,0.08);'>",
            "<style>",
            """
            .excel-table {
                border-collapse: collapse;
                font-family: 'Source Sans Pro', sans-serif;
                white-space: pre;
                color: #31333f;
                font-size: 14px;
            }
            .excel-table th, .excel-table td {
                border: 1px solid #e6e9ef;
                padding: 6px 8px;
                vertical-align: top;
            }
            .excel-table thead th {
                position: sticky;
                top: 0;
                background: rgba(245, 247, 250, 0.95);
                z-index: 3;
                text-align: center;
                font-weight: 700;
            }
            .excel-table tbody th {
                position: sticky;
                left: 0;
                background: rgba(245, 247, 250, 0.95);
                z-index: 2;
                text-align: right;
                font-weight: 600;
            }
            .first-row-highlight td {
                background: #00AFE9;
                color: #fff;
                font-weight: 600;
            }
            .corner {
                position: sticky;
                top: 0;
                left: 0;
                z-index: 4;
                background: rgba(245, 247, 250, 0.95);
                text-align: center;
                font-weight: 700;
            }
            """,
            "</style>",
            "<table class='excel-table'>"
        ]

        html_parts.append("<thead><tr><th class='corner'></th>")
        for c in range(1, max_col + 1):
            col_letter = _col_idx_to_letter(c)
            html_parts.append(f"<th style='min-width:{col_widths[c-1]}px;'>{html.escape(col_letter)}</th>")
        html_parts.append("</tr></thead>")

        html_parts.append("<tbody>")
        for r in range(1, max_row + 1):
            row_class = "first-row-highlight" if r == 1 else ""
            html_parts.append(f"<tr class='{row_class}'>")
            html_parts.append(f"<th>{r}</th>")
            for c in range(1, max_col + 1):
                cell = sheet.cell(row=r, column=c).value
                cell_text = "" if cell is None else str(cell)
                html_parts.append(f"<td style='min-width:{col_widths[c-1]}px;'>{html.escape(cell_text)}</td>")
            html_parts.append("</tr>")
        html_parts.append("</tbody></table></div>")

        st.markdown("\n".join(html_parts), unsafe_allow_html=True)
