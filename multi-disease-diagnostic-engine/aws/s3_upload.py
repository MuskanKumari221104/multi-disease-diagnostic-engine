import os, boto3, argparse
def upload_file(local_path,key):
    bucket=os.environ["AWS_S3_BUCKET"]
    boto3.client("s3",region_name=os.getenv("AWS_REGION","ap-south-1")).upload_file(local_path,bucket,key)
    return f"s3://{bucket}/{key}"
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("local_path");p.add_argument("key");a=p.parse_args()
    print(upload_file(a.local_path,a.key))
