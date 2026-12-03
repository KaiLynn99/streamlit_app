import streamlit as st
from datetime import datetime, timedelta


# 1. Slider 실습
st.title('1. Slider 실습')

# 0~100 범위에서 숫자 선택
value = st.slider(
    '점수를 선택하세요.',
    min_value=0,
    max_value=100,
    value=50
)

# label     : 위젯에 표시할 이름
# min_value : 최솟값
# max_value : 최댓값
# value     : 기본값
# step      : 값의 증가 단위

st.write('선택한 점수:', value)


# 2. 범위 선택
st.title('2. 범위 선택')

values = st.slider(
    '점수 범위를 선택하세요.',
    min_value=0,
    max_value=100,
    value=(25, 75)
)

# value를 튜플로 지정하면 범위 선택 가능
# 반환값 : (시작값, 종료값) 형태의 튜플

st.write('선택한 범위:', values)

# 튜플의 각 값 사용
start = values[0]
end = values[1]

st.write(f'시작 점수: {start}')
st.write(f'종료 점수: {end}')


# 3. Slider Step 옵션
st.title('3. Slider Step 옵션')

age = st.slider(
    '나이를 선택하세요.',
    min_value=10,
    max_value=100,
    value=30,
    step=5
)

# step=5 : 5씩 증가하거나 감소

st.write('선택한 나이:', age)


# 4. 날짜 및 시간 선택
st.title('4. 날짜 및 시간 선택')

# 시작 날짜와 종료 날짜
start_date = datetime(2026, 1, 1, 0, 0)
end_date = datetime(2026, 1, 7, 23, 0)

# 날짜와 시간 선택
selected_time = st.slider(
    '약속 시간을 선택하세요.',
    min_value=start_date,
    max_value=end_date,
    value=datetime(2026, 1, 3, 12, 0),
    step=timedelta(hours=1),
    format='MM/DD HH:mm'
)

# datetime() : 날짜와 시간 객체 생성
# timedelta() : 시간 간격을 나타내는 객체 생성
# step=timedelta(hours=1) : 1시간 단위로 선택
# format : 화면에 표시할 날짜 및 시간 형식

st.write('선택한 약속 시간:', selected_time)