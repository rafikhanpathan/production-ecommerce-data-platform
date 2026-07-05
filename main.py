from src.utils.spark_session import get_spark_session
from src.ingestion.reader import (read_customers,read_orders)
from src.transformation.customer_orders import customer_order_summary
from src.ingestion.loader import write_parquet
from config.paths import S3_GOLD_PATH


def run_pipeline():
    """
    Execute the data pipeline.
    """

    spark = get_spark_session()
    spark.sparkContext.setLogLevel("ERROR")

    print("=" * 50)
    print("E-Commerce Data Pipeline Started")
    print(f"Spark Version: {spark.version}")
    print("=" * 50)


    customers_df = read_customers(spark)
    print("Customers DataFrame Schema:")
    customers_df.printSchema()
    customers_df.show(5,truncate=False)


    orders_df = read_orders(spark)
    print("\nOrders DataFrame Schema:")
    orders_df.printSchema()
    orders_df.show(5,truncate=False)

    customer_orders_df = customer_order_summary(
    customers_df,
    orders_df
    )

    print("\nCustomer Order Summary")

    customer_orders_df.show(10, truncate=False)

    
    write_parquet(
    customer_orders_df,
    S3_GOLD_PATH
   )
    
    print("\nCustomer Order Summary written successfully!")
    


def main():
    run_pipeline()


if __name__ == "__main__":
    main()