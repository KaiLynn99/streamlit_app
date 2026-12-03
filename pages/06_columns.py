import streamlit as st


# 1. 화면 분할
# columns() : 화면을 여러 개의 세로 영역으로 분할

st.title('1. Columns 실습')

# 동일한 너비의 컬럼 3개 생성
col1, col2, col3 = st.columns(3)

col1.metric(
    label='달러 USD',
    value='1,228원',
    delta='-12원'
)

col2.metric(
    label='일본 JPY',
    value='958원',
    delta='-7원'
)

col3.metric(
    label='유럽 EUR',
    value='1,335원',
    delta='11원'
)


# 2. 컬럼 너비 조정
# columns([2, 1]) : 2:1 비율로 화면 분할
# with : 지정한 컬럼 내부에 여러 요소 배치

st.title('2. 컬럼 너비 조정')

col1, col2 = st.columns([2, 1])

with col1:
    st.header('주요 분석')
    st.write('매출 데이터 분석 결과')

with col2:
    st.header('요약')
    st.metric('총매출', '1,500만 원')