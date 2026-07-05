from pyspark.sql import SparkSession
import pyspark


def get_spark_session():
    """
    Create or return an existing SparkSession.
    """

    spark = (
    SparkSession.builder
    .appName("E-Commerce Data Pipeline")
    .master("local[1]")
    .config("spark.driver.memory", "512m")
    .config("spark.executor.memory", "512m")
    .config("spark.sql.shuffle.partitions", "2")
    .config("spark.ui.enabled", "false")
.config("spark.eventLog.enabled", "false")
    .config(
        "spark.hadoop.fs.s3a.impl",
        "org.apache.hadoop.fs.s3a.S3AFileSystem"
    )
    .getOrCreate()
)


    spark.sparkContext.setLogLevel("ERROR")

    

    return spark


if __name__ == "__main__":
    spark = get_spark_session()

    try:
        df = spark.read.text(
        "s3a://ecommerce-data-platform-811821010679-ap-south-1-an/gold/"
        )

        print("Successfully connected to S3!")
        df.show()

    except Exception as e:
        print(e)

    print("Spark Version:", spark.version)
    print(
        "Hadoop Version:",
        spark.sparkContext._jvm.org.apache.hadoop.util.VersionInfo.getVersion()
    )

    print("PySpark Package Version :", pyspark.__version__)
    print("Spark Runtime Version   :", spark.version)
    print("PySpark Package Location:", pyspark.__file__)

