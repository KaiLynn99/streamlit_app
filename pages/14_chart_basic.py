# pip install koreanize-matplotlib seaborn

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import koreanize_matplotlib  # Matplotlib 그래프에서 한글 표시


# 실습용 DataFrame 생성
df = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "매출": [120, 150, 130, 180, 210]
})


# 1. Streamlit 기본 차트
st.subheader("1. Streamlit 기본 차트 출력하기")

# DataFrame을 직접 전달하여 차트 생성
# 마우스를 올리면 데이터 값을 확인할 수 있음
st.bar_chart(df, x="월", y="매출")

st.divider()


# 2. Seaborn 차트
st.subheader("2. pyplot()으로 Seaborn 차트 출력하기")

# fig : 전체 그래프 영역(Figure)
# ax  : 실제 그래프가 그려지는 영역(Axes)
fig, ax = plt.subplots()

# Seaborn 막대그래프 생성
sns.barplot(
    data=df,
    x="월",
    y="매출",
    ax=ax,
    color="skyblue"
)

# 그래프 제목 설정
ax.set_title("월별 매출")

# st.pyplot() : Matplotlib Figure를 Streamlit 화면에 출력
st.pyplot(fig)

st.divider()


# 3. 차트 API 비교
st.title("Streamlit chart API vs pyplot() API")

st.markdown('''
| 구분 | Streamlit 차트 (`st.bar_chart` 등) | Matplotlib·Seaborn + `st.pyplot(fig)` |
|---|---|---|
| 사용법 | DataFrame을 직접 전달 | Figure와 Axes를 생성하여 그래프 작성 |
| 꾸미기 | 세부 설정이 비교적 제한적 | 제목, 색상, 범례, 축 등을 자유롭게 설정 |
| 상호작용 | 마우스를 올려 데이터 확인 가능 | 기본적으로 정적인 이미지 출력 |
| 활용 | 빠른 데이터 확인, 간단한 대시보드 | 세부적인 시각화, 통계 그래프 |
| 한글 표시 | 일반적으로 별도 폰트 설정 불필요 | 한글 폰트 설정이 필요할 수 있음 |
''')