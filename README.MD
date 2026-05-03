# API → S3 → Snowflake Pipeline

An automated end-to-end data pipeline that ingests live job data 
from a public API into Snowflake using AWS services.

## Architecture
Arbeitnow API → AWS Lambda → S3 → SQS → Snowpipe → Snowflake

## Tech Stack
- Python 3.x
- AWS Lambda + S3 + SQS + IAM
- Snowflake (Snowpipe, VARIANT, LATERAL FLATTEN)

## Pipeline Flow
1. Lambda fetches live job data from Arbeitnow API
2. Raw JSON saved to S3 with timestamp-based filename
3. S3 event notification triggers SQS message
4. Snowpipe auto-ingests file into raw_jobs table (VARIANT column)
5. SQL flattening converts nested JSON into clean_jobs table

## Key Concepts Demonstrated
- Event-driven ingestion with Snowpipe AUTO_INGEST
- IAM trust policy setup for Snowflake-S3 integration
- Semi-structured data handling with VARIANT + LATERAL FLATTEN
- Decoupled architecture with S3 as raw landing zone

## Setup
1. Clone the repo
2. Create `.env` file with your AWS credentials (see `.env.example`)
3. Run `pip install -r requirements.txt`
4. Run `python fetch_jobs.py`