from pyspark.sql import DataFrame


def write_parquet(df: DataFrame, output_path: str) -> None:

    print(f"Writing parquet to: {output_path}")
    """
    Writes a DataFrame to Parquet format.

    Args:
        df: DataFrame to write
        output_path: Destination path
    """

    (
        df.write
        .mode("overwrite")
        .parquet(output_path)
    )