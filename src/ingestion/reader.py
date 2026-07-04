from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
from src.ingestion.schema import (customers_schema,orders_schema)

def read_customers(spark: SparkSession)-> DataFrame:
    """
    Read the customers data from a CSV file and return a DataFrame.
    """

    customers_df=(
        spark.read.option("header", "true")
        .schema(customers_schema)
        .csv("data/raw/olist_customers_dataset.csv")
    )
    return customers_df


def read_orders(spark: SparkSession) -> DataFrame:
    """
    Reads the orders dataset.
    """

    orders_df = (
        spark.read
        .option("header", True)
        .schema(orders_schema)
        .csv("data/raw/olist_orders_dataset.csv")
    )

    return orders_df