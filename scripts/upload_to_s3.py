import boto3
import os

def upload_files_to_s3():

    s3 = boto3.resource(
        service_name = 's3',
        region_name = 'us-east-1',
        aws_access_key_id = '',
        aws_secret_access_key = ''
    )
    print("here")
    folder_path = "/opt/airflow/transformed_data"
    for filename in os.listdir(folder_path):

        if filename.endswith(".csv"):
            local_path = os.path.join(folder_path, filename)
            s3.Bucket('impactfiles-pf').upload_file(Filename= local_path, Key=filename)
            print("Uploaded!!!!")
