from typing import Any
import ipaddress
import httpx
import pendulum

from airflow import DAG
from airflow.models.baseoperator import BaseOperator
from airflow.providers.standard.operators.bash import BashOperator
from airflow.decorators import task


# -------------------------------
# 1. Custom Operator: GET Request
# -------------------------------
class GetRequestOperator(BaseOperator):
    """
    Custom operator to send a GET request to the provided URL.

    Args:
        url (str): The URL to send the GET request to.
    """

    template_fields = ("url",)

    def __init__(self, *, url: str, **kwargs):
        super().__init__(**kwargs)
        self.url = url

    def execute(self, context: dict) -> dict:
        response = httpx.get(self.url)
        return response.json()


# -------------------------------
# 2. Define DAG
# -------------------------------
default_args = {
    "owner": "airflow",
    "retries": 1,
}

with DAG(
    dag_id="example_get_ip_dag",
    description="DAG to fetch external IP address and print it",
    schedule_interval=None,  # Manual run only
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    default_args=default_args,
    tags=["example"],
) as dag:

    # -------------------------------
    # 3. Task 1: Call custom operator
    # -------------------------------
    get_ip = GetRequestOperator(
        task_id="get_ip",
        url="http://httpbin.org/get",
    )

    # -------------------------------
    # 4. Task 2: Validate & prepare command
    # -------------------------------
    @task(multiple_outputs=True)
    def prepare_command(raw_json: dict[str, Any]) -> dict[str, str]:
        """Extract IP address and prepare a bash echo command."""
        external_ip = raw_json["origin"]

        try:
            ipaddress.ip_address(external_ip)  # validate IP format
            return {
                "command": (
                    f"echo 'Your Airflow worker is running from IP: {external_ip}'"
                )
            }
        except ValueError:
            raise ValueError(f"Invalid IP address: '{external_ip}'.")

    command_info = prepare_command(get_ip.output)

    # -------------------------------
    # 5. Task 3: Print IP info
    # -------------------------------
    echo_ip_info = BashOperator(
        task_id="echo_ip_info",
        bash_command=command_info["command"],
    )

    # Task dependencies
    get_ip >> command_info >> echo_ip_info
