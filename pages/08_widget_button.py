import streamlit as st
import numpy as np
import pandas as pd


# 1. 버튼 실습
st.title('1. Button 실습')

# 기본 버튼 생성
st.button('버튼')

# 버튼 클릭 이벤트
button1 = st.button('HELLO 경고창')

if button1:
    st.toast('안녕하세요')

# 버튼 클릭 여부 확인
button2 = st.button('버튼 클릭 여부 확인')

# st.button() : 버튼 생성
# 클릭했을 때 True, 클릭하지 않았을 때 False 반환
# st.toast() : 일시적인 알림 메시지 표시

if button2:
    st.write('버튼이 눌렸습니다!')
else:
    st.write('버튼을 기다리고 있습니다.')


# 2. 버튼을 이용한 계산
st.title('2. 버튼으로 계산하기')

if st.button('합계 계산 100 + 200 + 300 ?'):
    result = 100 + 200 + 300
    st.write(f'계산 결과: {result}')


# 3. 버튼을 이용한 난수 생성
st.title('3. 난수 생성 프로그램')

if st.button('난수 생성'):
    # 1~100 사이의 난수 5개 생성
    numbers = np.random.randint(1, 101, size=5)

    st.write('생성된 난수:', numbers)
    st.caption(type(numbers))


# 4. DataFrame을 CSV로 다운로드
st.title('4. CSV 다운로드')

# DataFrame 생성
df = pd.DataFrame({
    'name': ['Kim', 'Lee', 'Park'],
    'age': [25, 30, 28],
    'score': [90, 85, 95]
})

st.dataframe(df)

# to_csv() : DataFrame을 CSV 문자열로 변환
# index=False : 인덱스를 포함하지 않음
df_csv = df.to_csv(index=False)

# CSV 다운로드 버튼
st.download_button(
    label='CSV 파일로 다운로드',
    data=df_csv,
    file_name='sample.csv',
    mime='text/csv'
)

# label     : 버튼에 표시할 이름
# data      : 다운로드할 데이터
# file_name : 저장할 파일명
# mime      : 다운로드할 데이터의 MIME 타입