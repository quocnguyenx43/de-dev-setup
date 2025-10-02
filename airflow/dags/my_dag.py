from airflow.decorators import dag, task
import pendulum

@dag("condimem", start_date=pendulum.datetime(2025, 1, 1), schedule="@daily", catchup=False)
def taskflow_example():

    @task
    def extract() -> dict:
        return {"kley": 42, "Hello": 109}   # <- stored in XCom automatically

    @task
    def transform(data: dict) -> int:
        return data["kley"] * 2

    @task
    def load(result: int):
        print(f"Final result = {result}")

    load(transform(extract()))   # dependencies chained by function calls

example = taskflow_example()
