import boto3
import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Initialize the S3 client
s3_client = boto3.client(
    's3',
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION")
)

def upload_file_to_s3(file_data, filename):
    bucket_name = os.getenv("S3_BUCKET")
    try:
        s3_client.upload_fileobj(file_data, bucket_name, filename)
        # Return the public URL of the uploaded file
        return f"https://{bucket_name}.s3.{os.getenv('AWS_REGION')}.amazonaws.com/{filename}"
    except Exception as e:
        print(f"Error uploading to S3: {e}")
        raise e