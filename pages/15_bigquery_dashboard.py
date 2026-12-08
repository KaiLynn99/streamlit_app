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

st.divider()


## 2. theLook eCommerce 분석 보고서

st.title('2. theLook eCommerce 분석 보고서')


### 완료된 주문 상품 조회

# order_items와 products 테이블을 JOIN
# 완료된 주문 상품만 조회

query = """
    SELECT
        DATE_TRUNC(DATE(oi.created_at), MONTH) AS order_month,
        oi.order_id,
        oi.sale_price,
        p.category
    FROM `bigquery-public-data.thelook_ecommerce.order_items` AS oi
    JOIN `bigquery-public-data.thelook_ecommerce.products` AS p
        ON oi.product_id = p.id
    WHERE oi.status = 'Complete'
"""

# 쿼리 실행 및 DataFrame 변환
# 최대 청구 데이터 처리량을 1GiB로 제한

df = client.query(
    query,
    job_config=bigquery.QueryJobConfig(
        maximum_bytes_billed=1024 ** 3
    )
).to_dataframe(create_bqstorage_client=False)



## 3. 핵심 지표(KPI) 계산

# 전체 매출
total_sales = df['sale_price'].sum()

# 중복을 제외한 주문 수
total_orders = df['order_id'].nunique()

# 주문당 평균 매출
# 주문 수가 0인 경우 나눗셈 오류 방지
if total_orders > 0:
    average_order = total_sales / total_orders
else:
    average_order = 0


### 핵심 지표 표시

col1, col2, col3 = st.columns(3)

col1.metric('완료 주문 수', f'{total_orders:,}건')
col2.metric('완료 상품 매출', f'${total_sales:,.2f}')
col3.metric('주문당 평균 매출', f'${average_order:,.2f}')



## 4. 월별 매출 시각화

# 월별 매출액 집계
monthly_sales = (
    df.groupby('order_month', as_index=False)['sale_price']
    .sum()
    .sort_values('order_month')
    .rename(columns={
        'order_month': '월',
        'sale_price': '매출액'
    })
)

st.subheader('월별 매출')

# 선 그래프 출력
st.line_chart(
    monthly_sales,
    x='월',
    y='매출액'
)



## 5. 카테고리별 매출 시각화

# 카테고리별 매출액 집계
# 매출액 기준 내림차순 정렬 후 상위 10개 추출

category_sales = (
    df.groupby('category', as_index=False)['sale_price']
    .sum()
    .sort_values('sale_price', ascending=False)
    .head(10)
    .rename(columns={
        'category': '카테고리',
        'sale_price': '매출액'
    })
)

st.subheader('매출 상위 10개 카테고리')

# 막대그래프 출력
st.bar_chart(
    category_sales,
    x='카테고리',
    y='매출액'
)



## 6. 데이터 미리보기

st.subheader('데이터 미리보기')

st.dataframe(df.head(10), hide_index=True)