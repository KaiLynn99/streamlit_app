import streamlit as st
import pandas as pd


# 1. DataFrame 출력
# dataframe() : 정렬 및 탐색이 가능한 인터랙티브 표

st.title('1. DataFrame 출력')

df = pd.DataFrame({
    '상품명': ['노트북', '마우스', '키보드', '모니터'],
    '가격': [1500000, 30000, 80000, 350000],
    '판매량': [10, 50, 30, 20]
})

st.dataframe(df)                    # 기본 출력
st.dataframe(df, width='stretch')   # 화면 너비에 맞춤
st.dataframe(df, width=500)         # 너비 500px


# 2. 인덱스 숨기기
st.subheader('인덱스 숨기기')

st.dataframe(df, hide_index=True)


# 3. 컬럼별 출력 형식 지정
# column_config : 컬럼 이름 및 표시 형식 설정
# NumberColumn : 숫자형 컬럼 설정
# %d : 정수 출력

st.title('DataFrame 컬럼별 데이터 형식 지정')

st.dataframe(
    df,
    hide_index=True,
    column_config={
        '상품명': '상품 이름',
        '가격': st.column_config.NumberColumn(
            '판매 가격',
            format='%d 원'
        ),
        '판매량': st.column_config.NumberColumn(
            '판매 수량',
            format='%d 개'
        )
    }
)


# 4. 정적 테이블
# table() : 정렬 및 탐색 기능이 없는 정적 표

st.title('Static Table 실습')

df_static = pd.DataFrame({
    '이름': ['Kim', 'Lee', 'Park'],
    '나이': [25, 30, 28],
    '점수': [90, 85, 95]
})

st.table(df_static)


# 5. DataFrame과 Table 비교
st.title('st.dataframe() vs st.table()')

st.markdown('''
| 구분 | `st.dataframe()` | `st.table()` |
|---|---|---|
| 출력 형태 | 인터랙티브 표 | 정적 표 |
| 정렬 | 지원 | 미지원 |
| 데이터 탐색 | 지원 | 제한적 |
| 화면 크기 | 스크롤 가능 | 데이터 전체 표시 |
| 활용 | 대량 데이터 탐색 | 간단한 결과 요약 |
''')