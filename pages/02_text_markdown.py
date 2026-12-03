import streamlit as st

st.title('2_text_markdown.py')

# Markdown : HTML 태그 없이 기호를 이용해 문서를 구성하는 문법
# st.markdown() : Markdown 형식으로 출력


# 1. 제목과 글자 강조
st.title('1. 제목과 글자 강조')

st.markdown('# 제목 1')
st.markdown('## 제목 2')
st.markdown('### 제목 3')

st.markdown('**빅데이터 분석**')       # 굵게
st.markdown('*머신러닝 분석*')         # 기울임
st.markdown('~~기존 분석 결과~~')      # 취소선
st.markdown('파이썬 함수는 `print()`이다.')  # 인라인 코드


# 2. 목록
st.title('2. 목록 만들기')

# 순서가 없는 목록
st.markdown('''
- 데이터 수집
- 데이터 전처리
- 데이터 탐색
- 머신러닝 모델링
''')

# 순서가 있는 목록
st.markdown('''
1. 데이터 수집
2. 데이터 전처리
3. 데이터 분석
4. 모델 평가
''')


# 3. 색상과 이모티콘
st.title('3. 색상과 이모티콘')

# 색상 :color[텍스트]
st.markdown(':green[초록색 텍스트]')
st.markdown(':blue[파란색 텍스트]')
st.markdown(':red[빨간색 텍스트]')

st.markdown('**:blue[빅데이터 분석]**')  # 굵게 + 색상

# 이모티콘 :이모티콘명:
st.markdown('데이터 분석 :bar_chart:')
st.markdown('머신러닝 :robot:')
st.markdown('합격 :partying:')


# 4. 인용문과 구분선
st.title('4. 인용문과 구분선')

# > : 인용문
st.markdown('''
> 데이터는 새로운 시대의 자산이다.
> 데이터를 분석하면 새로운 가치를 발견할 수 있다.
''')

st.markdown('---')  # 구분선
st.text('다음 내용...')


# 5. 표
# :--- 왼쪽 / :---: 가운데 / ---: 오른쪽 정렬
st.title('5. Markdown 표 출력')

st.markdown('''
| 알고리즘 | 학습 유형 | 활용 분야 |
|:---|:---:|---:|
| LinearRegression | 지도학습 | 회귀 |
| LogisticRegression | 지도학습 | 분류 |
| KMeans | 비지도학습 | 군집화 |
''')


# 6. 링크 : [표시할 이름](URL)
st.title('6. 외부 사이트 연결')

st.markdown('[Streamlit 공식 홈페이지](https://streamlit.io)')
st.markdown('[Streamlit 문서](https://docs.streamlit.io)')