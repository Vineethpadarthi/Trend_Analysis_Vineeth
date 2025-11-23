import re
import pandas as pd
import numpy as np

USD_RE = re.compile(r"USD\s*[:/]?\s*([0-9]+(?:\.[0-9]+)?)", re.IGNORECASE)
QTY_RE = re.compile(r"QTY\W*([0-9,\.]+)", re.IGNORECASE)
MODEL_RE = re.compile(r"\b[A-Z]{1,4}-\d{1,4}(?:-\d{1,4})?\b")
CAP_RE = re.compile(r"(\d+(?:\.\d+)?\s*(?:ML|L|KG|KGS|G|MM|CM|IN|INCH))", re.IGNORECASE)

def parse_description(text):
    out = {'model_name': None, 'model_number': None, 'capacity': None,
           'material_type': None, 'embedded_qty': None, 'unit_price_usd': None}
    if not isinstance(text, str):
        return out
    # USD price
    m = USD_RE.search(text)
    if m:
        try:
            out['unit_price_usd'] = float(m.group(1).replace(',', ''))
        except:
            out['unit_price_usd'] = None
    # QTY
    m = QTY_RE.search(text)
    if m:
        try:
            out['embedded_qty'] = float(m.group(1).replace(',', ''))
        except:
            out['embedded_qty'] = None
    # model number
    m = MODEL_RE.search(text)
    if m:
        out['model_number'] = m.group(0)
        # model name heuristic: words before model_number
        before = text.split(out['model_number'])[0].strip()
        words = re.findall(r"[A-Za-z0-9\-]{2,}", before)
        if words:
            out['model_name'] = ' '.join(words[-4:]).strip()
    else:
        # fallback: take first 3 capitalized words (heuristic)
        words = re.findall(r"\b[A-Z][A-Za-z0-9\-]{1,}\b", text)
        if words:
            out['model_name'] = ' '.join(words[:3])
    # capacity
    m = CAP_RE.search(text)
    if m:
        out['capacity'] = m.group(0)
    # material_type (very basic): look for common materials
    lower = text.lower()
    for mat in ['steel','glass','wood','plastic','ceramic','silicone','rubber']:
        if mat in lower:
            out['material_type'] = mat
            break
    return out

def parse_description_series(series: pd.Series) -> pd.DataFrame:
    records = [parse_description(s) for s in series.fillna('')]
    return pd.DataFrame.from_records(records)
