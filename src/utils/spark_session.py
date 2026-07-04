from pyspark.sql import SparkSession


def get_spark_session():
    """
    Create or return an existing SparkSession.
    """

    spark = (
        SparkSession.builder
        .appName("E-Commerce Data Pipeline")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    return spark