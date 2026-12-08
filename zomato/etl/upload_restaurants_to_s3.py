import boto3
from pathlib import Path

# Define the local file path
file_path = Path(__file__).parent / "restaurants_cleaned.csv"

# Define S3 destination
bucket_name = "zomato-pipeline-mp"
s3_key = "raw/etl/restaurants_cleaned.csv"

# Create an S3 client
s3 = boto3.client("s3", region_name="ap-southeast-2")

# Upload the file
s3.upload_file(
    str(file_path),
    bucket_name,
    s3_key
)

print("File uploaded successfully to S3")