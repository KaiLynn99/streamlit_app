import json
import streamlit as st
from google.cloud import bigquery
from google.oauth2 import service_account


# 인증 정보 불러오기
key = json.loads(st.secrets["gcp_service_account_json"])

# 인증 객체 생성
credentials = service_account.Credentials.from_service_account_info(key)

# BigQuery Client 생성
client = bigquery.Client(
    project=key["project_id"],
    credentials=credentials
)


# 1. 사용자 데이터 조회
st.title('1. thelook_ecommerce.users 조회')

query = '''
    SELECT id, first_name, last_name, age, gender
    FROM `bigquery-public-data.thelook_ecommerce.users`
    ORDER BY id
    LIMIT 20
'''

df = client.query(
    query,
    job_config=bigquery.QueryJobConfig(
        maximum_bytes_billed=1024 ** 3
    )
).to_dataframe(create_bqstorage_client=False)

st.caption('thelook_ecommerce.users')
st.dataframe(df, hide_index=True)