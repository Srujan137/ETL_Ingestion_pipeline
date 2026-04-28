import pandas as pd
import os
# Read CSV

def transform_csv():
    
    folder_path = "/opt/airflow/data"
    download_path = "/opt/airflow/transformed_data"
    for filename in os.listdir(folder_path):
        if filename.endswith(".csv"):
            local_path = os.path.join(folder_path, filename)
            print(local_path)

            df = pd.read_csv(local_path, header=0)
            df = df.iloc[:, 1:] 
            df = df.astype(str)
            df = df.replace({'nan': '', 'None': ''})

            final_path = os.path.join(download_path,filename)
            df.to_csv(final_path, index=False)
            print("Done!!!")

