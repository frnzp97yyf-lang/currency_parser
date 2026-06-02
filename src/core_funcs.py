import requests
import xml.etree.ElementTree as ET
import sqlalchemy as sa
import json
from datetime import date

# --- Extract ---
def fetch_currency_rates():
    url = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    ns = {"ecb": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}
    root = ET.fromstring(response.content)

    rates = []
    for cube in root.findall(".//ecb:Cube[@currency]", ns):
        rates.append({
            "date": date.today(),
            "currency": cube.attrib["currency"],
            "rate": float(cube.attrib["rate"])
        })
    return rates

# --- Engine ---
def get_engine(user, password, host, port, database):
    conn_str = f"postgresql://{user}:{password}@{host}:{port}/{database}"
    return sa.create_engine(conn_str)

# --- Load JSON ---
def load_currency_map(json_path="currencies.json"):
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)

# --- Store ---
def store_currencies(engine, rates, currencies_table_name, json_path="currencies.json"):
    metadata = sa.MetaData()
    currencies_table = sa.Table(
        currencies_table_name, metadata,
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("code", sa.String, unique=True, nullable=False),
        sa.Column("name", sa.String),
        sa.Column("country", sa.String),
        extend_existing=True
    )
    metadata.create_all(engine)

    currency_map = load_currency_map(json_path)

    with engine.begin() as conn:
        for r in rates:
            info = currency_map.get(r["currency"], {"name": None, "country": None})
            conn.execute(
                sa.text(
                    f"INSERT INTO {currencies_table_name} (code, name, country) "
                    f"VALUES (:code, :name, :country) "
                    f"ON CONFLICT (code) DO NOTHING"
                ),
                {"code": r["currency"], "name": info["name"], "country": info["country"]}
            )

def store_currency_rates(engine, rates, currencies_table_name, rates_table_name):
    metadata = sa.MetaData()
    currencies_table = sa.Table(currencies_table_name, metadata, autoload_with=engine)
    rates_table = sa.Table(
        rates_table_name, metadata,
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("currency_code", sa.String, nullable=False),
        sa.Column("date", sa.Date, nullable=False),
        sa.Column("rate", sa.Numeric, nullable=False),
        extend_existing=True
    )
    metadata.create_all(engine)

    with engine.begin() as conn:
        for r in rates:
            conn.execute(
                rates_table.insert(),
                {
                    "currency_code": r["currency"],  # сохраняем код валюты
                    "date": r["date"],
                    "rate": r["rate"]
                }
            )

