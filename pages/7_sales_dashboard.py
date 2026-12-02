import streamlit as st
import pandas as pd


# 1. 페이지 제목
st.title('월별 매출 분석 대시보드')
st.caption('Streamlit Data Elements 종합 실습')

st.divider()  # 구분선


# 2. 분석 데이터 생성
df = pd.DataFrame({
    '월': ['1월', '2월', '3월', '4월', '5월', '6월'],
    '노트북': [100, 120, 150, 130, 180, 200],
    '모니터': [80, 90, 100, 110, 120, 140],
    '키보드': [50, 60, 70, 80, 90, 100]
})

# 월별 총매출 계산 (axis=1 : 행 방향 합계)
df['총매출'] = df[['노트북', '모니터', '키보드']].sum(axis=1)

# 핵심 지표 계산
total_sales = df['총매출'].sum()         # 전체 매출
avg_sales = df['총매출'].mean()          # 월평균 매출
current_sales = df['총매출'].iloc[-1]    # 최근 월 매출
previous_sales = df['총매출'].iloc[-2]   # 이전 월 매출
delta_sales = current_sales - previous_sales  # 증감액


# 3. 핵심 지표 출력
st.header('1. 핵심 매출 지표')

col1, col2, col3 = st.columns(3)

col1.metric(
    label='총매출',
    value=f'{total_sales:,}만 원'
)

# :,.1f : 천 단위 쉼표 + 소수점 첫째 자리
col2.metric(
    label='월평균 매출',
    value=f'{avg_sales:,.1f}만 원'
)

col3.metric(
    label='6월 매출',
    value=f'{current_sales:,}만 원',
    delta=f'{delta_sales:+,}만 원'
)


# 4. 월별 매출 데이터
st.divider()
st.header('2. 월별 매출 데이터')

st.dataframe(
    df,
    width='stretch',
    hide_index=True
)


# 5. 상품별 매출 요약
st.divider()
st.header('3. 상품별 매출 요약')

# 상품별 전체 매출 합계
product_sales = pd.DataFrame({
    '상품명': ['노트북', '모니터', '키보드'],
    '총매출': [
        df['노트북'].sum(),
        df['모니터'].sum(),
        df['키보드'].sum()
    ]
})

st.table(product_sales)


# 6. 분석 결과 출력
st.divider()
st.header('4. 분석 결과')

st.write(f'전체 매출은 {total_sales:,}만 원이다.')
st.write(f'월평균 매출은 {avg_sales:,.1f}만 원이다.')
st.write(f'6월 매출은 전월 대비 {delta_sales:+,}만 원 변화하였다.')

st.caption('본 데이터는 Streamlit 실습을 위한 가상 데이터이다.')