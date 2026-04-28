import snowflake.connector

def load_files_to_snowflake():
    SNOWFLAKE_CONN = {
        "user": "dbt",
        "password": "",
        "account": "",
        "warehouse": "COMPUTE_WH",
        "database": "IMPACTDATA",
        "schema": "RAW"
    }

    S3_STAGE = "IMPACTSTAGE"
    TABLE_NAME = "forklift_impacts_new_again"   # staging table with VARCHAR

    conn = snowflake.connector.connect(**SNOWFLAKE_CONN)
    cur = conn.cursor()

    # Create staging table with all VARCHAR columns
    cur.execute(f"""
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
            Usage_Event_ID VARCHAR,
            Veh_Ext_ID VARCHAR,
            Impact_ID VARCHAR,
            Shift_ID VARCHAR,
            Shift_Name VARCHAR,
            Shift_Start VARCHAR,
            Shift_End VARCHAR,
            Vehicle VARCHAR,
            Make VARCHAR,
            Model VARCHAR,
            Year VARCHAR,
            Vehicle_Type VARCHAR,
            Operator VARCHAR,
            Last_Name VARCHAR,
            First_Name VARCHAR,
            MI VARCHAR,
            Org_Code VARCHAR,
            Access_ID VARCHAR,
            Opr_Ext_ID VARCHAR,
            Opr_Class VARCHAR,
            Job_Title VARCHAR,
            Impact_Date VARCHAR,
            Status_Pre_Impact VARCHAR,
            Status_At_Impact VARCHAR,
            Status_Post_Impact VARCHAR,
            Impact_Loc VARCHAR,
            Max_G_Impact VARCHAR,
            Max_Duration VARCHAR,
            Impact_Ratio VARCHAR,
            XPos VARCHAR,
            YPos VARCHAR,
            Severity VARCHAR,
            Severity_Code VARCHAR,
            Mins_to_Logoff VARCHAR,
            Impact_Level VARCHAR,
            MIL_Threshold VARCHAR,
            Impact_Direction VARCHAR,
            Usage_Rec_Count VARCHAR,
            Login_Hrs VARCHAR,
            Max_Speed VARCHAR
        )
    """)

    print("✅ table  created here")

    # Load ALL CSVs from stage
    cur.execute(f"""
        COPY INTO {TABLE_NAME}
        FROM @{S3_STAGE}
        FILE_FORMAT = (TYPE = 'CSV' SKIP_HEADER = 1 FIELD_OPTIONALLY_ENCLOSED_BY= '"');
    """)

    print("✅ Data loaded into Snowflake (staging table with VARCHAR columns)")


    conn.commit()
    cur.close()
    conn.close()



    

