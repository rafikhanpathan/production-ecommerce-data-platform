import boto3

from pyspark.sql import SparkSession

s3_client = boto3.client("s3")
response = s3_client.list_buckets()
for bucket in response["Buckets"]:
    bucket_name= bucket["Name"]
    bucket_Creation_date= bucket["CreationDate"]
    print(f"Bucket Name: {bucket_name}, Creation Date: {bucket_Creation_date}")