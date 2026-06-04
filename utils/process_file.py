import pandas as pd
import json


def open_file(file, cols='A'):
    df = None
    if file.endswith('.txt'):
        with open(file, 'r', encoding='utf-8') as f:
            df = f.read()
        return df
    elif file.endswith('.csv'):
        df = pd.read_csv(file, encoding='gbk', usecols=cols)
    elif file.endswith('.xls'):
        df = pd.read_excel(file, engine='xlrd', usecols=cols)
    elif file.endswith('.xlsx'):
        df = pd.read_excel(file, engine='openpyxl', usecols=cols)
    return df.to_string(index=False)


def load_json(file):
    with open(file, 'r', encoding='utf-8') as f:
        return json.load(f)

