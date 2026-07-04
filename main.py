from src.utils.spark_session import get_spark_session


def run_pipeline():
    """
    Execute the data pipeline.
    """

    spark = get_spark_session()

    print("=" * 50)
    print("E-Commerce Data Pipeline Started")
    print(f"Spark Version: {spark.version}")
    print("=" * 50)

    spark.stop()


def main():
    run_pipeline()


if __name__ == "__main__":
    main()