import streamlit as st
import pandas as pd


# 1. Metric 기본 사용
# metric() : 핵심 지표(KPI)를 카드 형태로 출력
# label : 지표 이름
# value : 현재 값
# delta : 변화량
# delta_color : 변화량의 색상
# help : 추가 설명

st.title('1. Metric 실습')

# 온도
st.metric(
    label='온도',
    value='10°C',
    delta='1.2°C'
)

# 주식 가격
st.metric(
    label='삼성전자',
    value='61,000 원',
    delta='-1,200 원'
)


# 2. 변화량 출력
st.title('2. Metric 변화량')

# 증가
st.metric('매출액', '1,500만 원', '200만 원')

# 감소
st.metric('방문자 수', '1,200명', '-300명')

# 변화 없음
st.metric('재고 수량', '500개', '0개')


# 3. 변화량 색상 설정
# normal : 양수 초록색, 음수 빨간색
# inverse : 양수 빨간색, 음수 초록색
# off : 회색

st.title('3. Delta Color 옵션')

st.metric(
    '매출액',
    '1,500만 원',
    '200만 원',
    delta_color='normal'
)

st.metric(
    '불량률',
    '5%',
    '2%',
    delta_color='inverse'
)

st.metric(
    '방문자 수',
    '1,200명',
    '100명',
    delta_color='off'
)


# 4. 매출 분석 실습
st.title('4. 매출 분석 KPI')

df = pd.DataFrame({
    '월': ['1월', '2월', '3월', '4월'],
    '매출': [1000, 1200, 1500, 1800]
})

# 최근 매출과 이전 매출
current = df['매출'].iloc[-1]
previous = df['매출'].iloc[-2]

# 매출 증감액
delta = current - previous

# :, : 천 단위 쉼표
# :+, : 부호 표시 + 천 단위 쉼표

st.metric(
    label='4월 매출액',
    value=f'{current:,}만 원',
    delta=f'{delta:+,}만 원'
)

st.dataframe(df, hide_index=True)