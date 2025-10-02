from __future__ import annotations
import pendulum
from airflow.sdk import asset, dag, task
from airflow.providers.amazon.aws.hooks.s3 import S3Hook

BUCKET = "demo-bucket"

@asset(uri=f"s3://{BUCKET}/raw/customers.csv", schedule=None)
def raw_customers():
    """Represents raw customers CSV uploaded to S3."""
    pass


@asset(uri=f"s3://{BUCKET}/processed/customers.parquet", schedule=None)
def processed_customers(self, context, raw_customers):
    """Represents transformed data depending on raw_customers."""
    print("Processing customers.csv -> customers.parquet")
    print(f"Context: {context}")
    print("Upstream event metadata:", context["inlet_events"][raw_customers])


@dag(
    schedule=raw_customers | processed_customers,  # triggers when assets updated
    start_date=pendulum.datetime(2024, 1, 1, tz="UTC"),
    catchup=False,
    tags=["asset-etl"],
)
def asset_etl_pipeline():
    @task
    def upload_raw_data():
        """Simulate uploading raw CSV to S3."""
        hook = S3Hook(aws_conn_id="minio_conn")
        hook.load_string(
            string_data="id,name\n1,Alice\n2,Bob\n",
            key="raw/customers.csv",
            bucket_name=BUCKET,
            replace=True,
        )
        print("Uploaded raw/customers.csv")

    @task
    def transform_data():
        """Read CSV from S3 and write a Parquet file back."""
        import pandas as pd
        import io

        hook = S3Hook(aws_conn_id="minio_conn")
        raw_data = hook.read_key("raw/customers.csv", BUCKET)

        df = pd.read_csv(io.StringIO(raw_data))
        df["name"] = df["name"].str.upper()  # transform
        out_buf = io.BytesIO()
        df.to_parquet(out_buf, index=False)

        hook.load_bytes(out_buf.getvalue(), key="processed/customers.parquet", bucket_name=BUCKET, replace=True)
        print("Wrote processed/customers.parquet")

    upload_raw_data() >> transform_data()


asset_etl_pipeline()
