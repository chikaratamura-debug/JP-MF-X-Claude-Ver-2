"""資料を文字にして標準出力に出す（読むだけ。通信しない・書き換えない）。

使い方: python3 -I tools/read_doc.py <files/ の中のファイル>
対応: .pdf / .csv / .tsv / .xlsx / .xlsm / .xls / .docx / .txt
文字コードは UTF-8 → CP932（Shift_JIS）の順に試す。
"""
import csv
import io
import os
import subprocess
import sys

ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), "..", "files"))


def text_of(raw: bytes) -> str:
    for enc in ("utf-8-sig", "cp932"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def read_pdf(path):
    try:
        out = subprocess.run(["pdftotext", "-layout", path, "-"],
                             capture_output=True, check=True, timeout=120)
        txt = out.stdout.decode("utf-8", errors="replace")
    except (OSError, subprocess.SubprocessError):
        from pypdf import PdfReader
        txt = "\n".join((p.extract_text() or "") for p in PdfReader(path).pages)
    if not txt.strip():
        txt = "(文字が取れませんでした。画像のPDFの可能性があります。Read ツールでページを画像として読んでください)"
    return txt


def read_csv(path, delim):
    with open(path, "rb") as f:
        rows = csv.reader(io.StringIO(text_of(f.read())), delimiter=delim)
        return "\n".join("\t".join(r) for r in rows)


def read_xlsx(path):
    from openpyxl import load_workbook
    wb = load_workbook(path, read_only=True, data_only=True)
    parts = []
    for ws in wb.worksheets:
        parts.append(f"=== シート: {ws.title} ===")
        for row in ws.iter_rows(values_only=True):
            if any(v is not None for v in row):
                parts.append("\t".join("" if v is None else str(v) for v in row))
    return "\n".join(parts)


def read_xls(path):
    import xlrd
    wb = xlrd.open_workbook(path)
    parts = []
    for ws in wb.sheets():
        parts.append(f"=== シート: {ws.name} ===")
        for i in range(ws.nrows):
            parts.append("\t".join(str(v) for v in ws.row_values(i)))
    return "\n".join(parts)


def read_docx(path):
    import docx
    d = docx.Document(path)
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for r in t.rows:
            parts.append("\t".join(c.text for c in r.cells))
    return "\n".join(parts)


def main():
    if len(sys.argv) != 2:
        sys.exit("使い方: python3 -I tools/read_doc.py <files/ の中のファイル>")
    path = os.path.realpath(sys.argv[1])
    if not path.startswith(ROOT + os.sep):
        sys.exit("files/ の中のファイルだけを読めます。")
    ext = os.path.splitext(path)[1].lower()
    readers = {
        ".pdf": read_pdf,
        ".csv": lambda p: read_csv(p, ","),
        ".tsv": lambda p: read_csv(p, "\t"),
        ".xlsx": read_xlsx, ".xlsm": read_xlsx,
        ".xls": read_xls,
        ".docx": read_docx,
        ".txt": lambda p: text_of(open(p, "rb").read()),
    }
    if ext not in readers:
        sys.exit(f"対応していない形式です: {ext}")
    print(readers[ext](path))


if __name__ == "__main__":
    main()
