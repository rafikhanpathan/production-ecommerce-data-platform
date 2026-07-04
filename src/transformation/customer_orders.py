from pyspark.sql import DataFrame
from pyspark.sql.functions import count


def customer_order_summary(customers_df: DataFrame,
                           orders_df: DataFrame) -> DataFrame:

    customer_orders_df = (
        customers_df
        .join(
            orders_df,
            on="customer_id",
            how="inner"
        )
        .groupBy(
            "customer_id",
            "customer_city",
            "customer_state"
        )
        .agg(
            count("order_id").alias("total_orders")
        )
    )

    return customer_orders_df