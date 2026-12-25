import boto3
from botocore.exceptions import LoginRefreshRequired, ClientError

def get_bucket_name(bucket, default_name='Unknown'):
    return bucket.get('Name', default_name)

def format_creation_date(creation_date):

    if creation_date is None:
        return 'Unknown'
    
    return creation_date.strftime('%Y-%m-%d %H:%M:%S')

def get_s3_buckets(s3_client):
    try:
        response = s3_client.list_buckets()
    except LoginRefreshRequired:
        print('AWS session expired. Please login again')
        return None
    except ClientError as e:
        error_details = e.response.get("Error", {})
        error_code = error_details.get("Code", "Unknown")
        message_error = error_details.get("Message", "Unknown")
        metadata = e.response.get("ResponseMetadata", {})
        status_code = metadata.get("HTTPStatusCode")
        print(f"AWS error: {error_code}")
        print(f"message_error: {message_error}")
        print(f"HTTP Status Code: {status_code}")
        return None
    else:
        return response.get("Buckets", [])
    finally:
        print("AWS request finished")

    

def display_buckets(buckets):
    if not buckets:
        print('No buckets found')
        return
   
    for bucket in buckets:
        creation_date = bucket.get('CreationDate')
        formatted_date = format_creation_date(creation_date)

        bucket_name = get_bucket_name(bucket)

        print(f'Bucket: {bucket_name}')
        print(f'Created: {formatted_date}')

def main():

    session = boto3.Session(profile_name='aws-genai')
    s3_client = session.client('s3')

    buckets = get_s3_buckets(s3_client)

    if buckets is None:
        return

    display_buckets(buckets)

if __name__ == '__main__':
    main()