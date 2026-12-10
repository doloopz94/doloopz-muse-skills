#!/usr/bin/env python3
"""Profile a CSV or Excel file before any report computation.

Prints: shape, columns (dtype, non-null, null %, distinct values,
sample values), numeric summaries, top categorical values, and date
coverage. Run this first, read the whole output, and compute every
report number from the same file. Never invent rows or fix values.

Usage:
    python3 profile_data.py data.csv
    python3 profile_data.py data.xlsx --sheet "Sheet1"
    python3 profile_data.py data.csv --json

Needs: pandas, openpyxl (for .xlsx).
"""
import argparse
import json
import sys
import warnings

import pandas as pd

warnings.filterwarnings("ignore")


def load(path, sheet=None):
    if path.lower().endswith(".csv"):
        try:
            return pd.read_csv(path), None
        except UnicodeDecodeError:
            return pd.read_csv(path, encoding="latin-1"), None
    if path.lower().endswith((".xlsx", ".xls")):
        book = pd.ExcelFile(path)
        name = sheet or book.sheet_names[0]
        if name not in book.sheet_names:
            raise SystemExit("Sheet %r tidak ditemukan. Pilihan: %s" % (name, book.sheet_names))
        return pd.read_excel(book, sheet_name=name), book.sheet_names
    raise SystemExit("Format tidak didukung: %s (pakai .csv / .xlsx / .xls)" % path)


def looks_like_date(series):
    if series.dtype.kind in "mM":
        return True
    sample = series.dropna().astype(str).head(50)
    if sample.empty:
        return False
    parsed = pd.to_datetime(sample, errors="coerce")
    return parsed.notna().mean() >= 0.8


def profile(df):
    cols = []
    for name in df.columns:
        s = df[name]
        n = len(s)
        non_null = int(s.notna().sum())
        entry = {
            "column": str(name),
            "dtype": str(s.dtype),
            "non_null": non_null,
            "null_pct": round(100.0 * (n - non_null) / n, 1) if n else 0.0,
            "n_unique": int(s.nunique(dropna=True)),
            "sample": [str(v) for v in s.dropna().head(3).tolist()],
        }
        if pd.api.types.is_numeric_dtype(s):
            d = s.describe()
            entry["numeric"] = {k: round(float(v), 2) for k, v in d.items()}
        elif looks_like_date(s):
            parsed = pd.to_datetime(s, errors="coerce")
            entry["date_range"] = [str(parsed.min().date()), str(parsed.max().date())]
        else:
            top = s.value_counts(dropna=True).head(5)
            entry["top_values"] = {str(k): int(v) for k, v in top.items()}
        cols.append(entry)
    return {"rows": int(len(df)), "columns": int(len(df.columns)), "detail": cols}


def as_text(path, sheets, prof):
    out = ["FILE: %s" % path]
    if sheets:
        out.append("SHEETS: %s" % ", ".join(sheets))
    out.append("BARIS: %d  KOLOM: %d" % (prof["rows"], prof["columns"]))
    for c in prof["detail"]:
        out.append("")
        out.append("KOLOM: %s  [%s]  terisi %d (kosong %.1f%%)  unik %d" % (
            c["column"], c["dtype"], c["non_null"], c["null_pct"], c["n_unique"]))
        out.append("  contoh: %s" % "; ".join(c["sample"]))
        if "numeric" in c:
            num = c["numeric"]
            out.append("  angka: count=%s mean=%s min=%s p50=%s max=%s" % (
                num.get("count"), num.get("mean"), num.get("min"),
                num.get("50%"), num.get("max")))
        if "date_range" in c:
            out.append("  rentang tanggal: %s s.d. %s" % tuple(c["date_range"]))
        if "top_values" in c:
            out.append("  teratas: %s" % ", ".join(
                "%s (%d)" % kv for kv in c["top_values"].items()))
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Profil ringkas file CSV/Excel.")
    ap.add_argument("path", help="File .csv / .xlsx / .xls")
    ap.add_argument("--sheet", default=None, help="Nama sheet Excel (default: pertama)")
    ap.add_argument("--json", action="store_true", help="Keluaran JSON")
    args = ap.parse_args()
    try:
        df, sheets = load(args.path, args.sheet)
    except FileNotFoundError:
        raise SystemExit("File tidak ditemukan: %s" % args.path)
    if df.empty:
        raise SystemExit("File kosong (0 baris): %s" % args.path)
    prof = profile(df)
    if args.json:
        print(json.dumps({"file": args.path, "sheets": sheets, **prof},
                         ensure_ascii=False, indent=1, default=str))
    else:
        print(as_text(args.path, sheets, prof))


if __name__ == "__main__":
    main()
