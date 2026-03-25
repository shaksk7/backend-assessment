import requests
import dlt
from datetime import datetime

FLASK_BASE_URL = "http://mock-server:5000"

def fetch_all_customers():
    all_customers = []
    page = 1
    limit = 10

    while True:
        response = requests.get(
            f"{FLASK_BASE_URL}/api/customers",
            params={"page": page, "limit": limit}
        )
        data = response.json()
        all_customers.extend(data["data"])

        if len(all_customers) >= data["total"]:
            break
        page += 1

    return all_customers

def load_customers_with_dlt(customers: list, database_url: str):

    @dlt.resource(
        name="customers",
        write_disposition="merge",
        primary_key="customer_id"
    )
    def customers_resource():
        # yield from converted_customers
        yield customers

    pipeline = dlt.pipeline(
        pipeline_name="customer_pipeline",
        destination=dlt.destinations.postgres(database_url),
        dataset_name="public"
    )

    load_info = pipeline.run(customers_resource())
    return load_info