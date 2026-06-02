from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, date
import requests
import xml.etree.ElementTree as ET

# Default DAG arguments
default_args = {
    "owner": "arai",
    "start_date": datetime(2026, 6, 2),
    "retries": 1,
}

# Function to check if ECB XML has today's date
def check_ecb_xml():
    url = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
    response = requests.get(url)
    root = ET.fromstring(response.content)

    # Extract the 'time' attribute from the XML
    namespaces = {"gesmes": "http://www.gesmes.org/xml/2002-08-01",
                  "def": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}
    cube = root.find(".//def:Cube[@time]", namespaces)
    xml_date = datetime.strptime(cube.attrib["time"], "%Y-%m-%d").date()

    if xml_date < date.today():
        raise ValueError("Holiday detected — ECB did not publish new XML today.")

# DAG definition
with DAG(
    dag_id="currency_etl_dag",
    default_args=default_args,
    schedule="30 22 * * *",  # run daily at 22:30 Almaty time
    catchup=False,
    tags=["currency", "etl"],
) as dag:

    # Task 1: Check ECB XML date
    check_xml = PythonOperator(
        task_id="check_ecb_xml",
        python_callable=check_ecb_xml
    )

    # Task 2: Run ETL pipeline via run.sh
    run_etl = BashOperator(
        task_id="run_currency_etl",
        bash_command='bash -c "/Users/lord/Desktop/currency_parser/run.sh"'
    )

    # Task order: check first, then run ETL
    check_xml >> run_etl
