from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

DBT = "/opt/airflow/dbt_venv/bin/dbt"
DBT_PROJECT = "/opt/airflow/dbt/zomato"
ETL_PATH = "/opt/airflow/dbt/zomato/etl"

with DAG(
    dag_id="zomato_etl",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    default_args={
        "retries": 1,
        "retry_delay": timedelta(minutes=1)
    },
    tags=["zomato", "etl", "python", "dbt"]
) as dag:

    # Task 1: Extract and transform
    extract_transform = BashOperator(
        task_id="extract_transform",
        bash_command=f"python {ETL_PATH}/restaurants_etl.py"
    )

    # Task 2: Upload transformed file to S3
    upload_to_s3 = BashOperator(
        task_id="upload_to_s3",
        bash_command=f"python {ETL_PATH}/upload_restaurants_to_s3.py"
    )

    # Task 3: Load transformed data into Snowflake
    load_snowflake = SQLExecuteQueryOperator(
        task_id="load_snowflake",
        conn_id="snowflake_default",
        sql=[
            "USE WAREHOUSE ZOMATO_WH",

            """
            CREATE TEMPORARY TABLE ZOMATO.RAW.RESTAURANTS_ETL_LOAD
            LIKE ZOMATO.RAW.RESTAURANTS_ETL
            """,

            """
            COPY INTO ZOMATO.RAW.RESTAURANTS_ETL_LOAD
            FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE/etl/
            FILES = ('restaurants_cleaned.csv')
            FILE_FORMAT = (
                TYPE = CSV
                SKIP_HEADER = 1
                FIELD_OPTIONALLY_ENCLOSED_BY = '"'
                EMPTY_FIELD_AS_NULL = TRUE
                ESCAPE_UNENCLOSED_FIELD = NONE
            )
            ON_ERROR = 'ABORT_STATEMENT'
            FORCE = TRUE
            """,

            """
            SELECT 1 / COUNT(*)
            FROM ZOMATO.RAW.RESTAURANTS_ETL_LOAD
            """,

            """
            INSERT OVERWRITE INTO ZOMATO.RAW.RESTAURANTS_ETL
            SELECT *
            FROM ZOMATO.RAW.RESTAURANTS_ETL_LOAD
            """
        ],
        split_statements=True,
        autocommit=True
    )

    # Task 4: Build dbt models and run tests
    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=(
            f"{DBT} build --select stg_restaurants_etl+ "
            f"--project-dir {DBT_PROJECT} "
            f"--profiles-dir {DBT_PROJECT}"
        )
    )

    # Define task dependencies
    extract_transform >> upload_to_s3 >> load_snowflake >> dbt_build