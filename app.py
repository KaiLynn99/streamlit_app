import streamlit as st

# app.py : 웹앱의 시작 파일
# pages/ : 하위 페이지 및 사이드바 메뉴 자동 생성
# pages 폴더는 app.py와 같은 위치에 생성
# 실행 명령어 : streamlit run app.py

st.title('Streamlit 학습')

# 일반 문자열 출력
st.text('Streamlit의 기본 기능과 API 실습')

# Markdown을 이용한 표 출력
st.header('API 설명')

st.markdown('''
| 함수 | 기능 |
|---|---|
| `st.title()` | 큰 제목 |
| `st.header()` | 중간 제목 |
| `st.subheader()` | 하위 제목 |
| `st.caption()` | 부가 설명 |
| `st.text()` | 일반 문자열 출력 |
| `st.write()` | 다양한 자료형 출력 |
| `st.markdown()` | Markdown 출력 |
| `st.code()` | 소스 코드 출력 |
| `st.latex()` | 수학 수식 출력 |
| `st.divider()` | 구분선 |
| `st.dataframe()` | 인터랙티브 표 |
| `st.table()` | 정적 표 |
| `st.metric()` | 핵심 지표 표시 |
| `st.columns()` | 화면 분할 |
''')

st.header('Input Widgets')

st.markdown('''
| 함수 | 기능 | 반환값 |
|---|---|---|
| `st.button()` | 버튼 | bool |
| `st.download_button()` | 파일 다운로드 | bool |
| `st.checkbox()` | 체크박스 | bool |
| `st.radio()` | 단일 선택 | 선택값 |
| `st.selectbox()` | 드롭다운 선택 | 선택값 |
| `st.multiselect()` | 다중 선택 | list |
| `st.slider()` | 범위 선택 | int, float, tuple 등 |
| `st.text_input()` | 문자열 입력 | str |
| `st.number_input()` | 숫자 입력 | int, float |
| `st.date_input()` | 날짜 입력 | date 등 |
''')