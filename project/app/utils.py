import os
import boto3

def get_s3_client():
    region = os.getenv('AWS_REGION')
    return boto3.client('s3', region_name=region)

def upload_to_s3(bucket, key, body, content_type='application/octet-stream'):
    s3 = get_s3_client()
    extra = {}
    try:
        s3.put_object(Bucket=bucket, Key=key, Body=body, ContentType=content_type, ACL='public-read')
    except Exception:
        # re-raise for caller
        raise
