import requests
import boto3
import json
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# step 1: Fetch job data from the API
url = "https://www.arbeitnow.com/api/job-board-api"
response = requests.get(url)
data = response.json()

# step 2: convert the data to JSON format
json_data = json.dumps(data)

# step 3: unique filename with timestamp
timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
filename = f"job_data_{timestamp}.json"

# step 4: upload the file to S3
s3_client = boto3.client(
    's3',
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION"),
)

s3_client.put_object(
    Bucket=os.getenv("S3_BUCKET"),
    Key=f"raw/jobs/{filename}",
    Body=json_data,
)

print(f"Uploaded: raw/jobs/{filename}")