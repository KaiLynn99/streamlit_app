import streamlit as st
import pandas as pd

# 1. 제목 출력
# title : 대표 제목
# header : 영역 제목
# subheader : 하위 제목

st.title('1_text_elements.py')
st.header('1. 데이터 분석')
st.subheader('1-1. 데이터 수집')


# 2. 일반 텍스트 출력
st.text('일반 문자열 출력')
st.caption('작은 글씨의 보조 설명')


# 3. write() : 자료형에 따라 적절한 형태로 출력
st.title('st.write() 활용')

st.write('빅데이터 분석')       # 문자열
st.write(100)                 # 숫자
st.write([10, 20, 30, 40])     # 리스트

# 딕셔너리
st.write({
    'name': '홍길동',
    'age': 25,
    'job': 'Data Analyst'
})

# DataFrame
df = pd.DataFrame({
    'name': ['Kim', 'Lee', 'Park'],
    'score': [90, 85, 95]
})

st.write(df)


# 4. 페이지 이동
# button() : 클릭한 실행에서 True 반환
# switch_page() : 지정한 페이지로 이동

if st.button('2_text_markdown.py로 이동'):
    st.switch_page('pages/2_text_markdown.py')