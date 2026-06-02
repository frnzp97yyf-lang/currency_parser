import configparser
from src.core_funcs import get_engine, fetch_currency_rates, store_currencies, store_currency_rates

def run_etl(config_path="config.ini"):
    # Read config
    config = configparser.ConfigParser()
    config.read(config_path)
    creds = config["postgresql"]

    # Define table names
    currencies_table_name = "currencies"
    rates_table_name = "currency_rates"

    # Create engine
    engine = get_engine(
        user=creds["user"],
        password=creds["password"],
        host=creds["host"],
        port=creds["port"],
        database=creds["database"]
    )

    # ETL steps
    rates = fetch_currency_rates()
    print("Fetched rates:", rates)

    store_currencies(engine, rates, currencies_table_name, "currencies.json")
    store_currency_rates(engine, rates, currencies_table_name, rates_table_name)


    print("ETL pipeline completed successfully.")

if __name__ == "__main__":
    run_etl("config.ini")
