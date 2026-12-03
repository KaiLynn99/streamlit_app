import streamlit as st


# 1. Text Input 실습
st.title('1. Text Input 실습')

# 문자열 입력
title = st.text_input(
    label='가고 싶은 여행지가 있나요?',
    placeholder='여행지를 입력해 주세요.'
)

# label       : 입력 항목 이름
# placeholder : 입력창 안내 문구
# value       : 기본 입력값
# max_chars   : 최대 입력 문자 수
# type        : 입력 유형(text/password)
# 반환값      : 문자열(str)

st.write('선택한 여행지:', title)


# 2. 입력값 유효성 검증
st.title('2. 입력값 유효성 검증')

place = st.text_input(
    '여행지를 입력하세요.',
    placeholder='예: 도쿄'
)

# 입력값이 빈 문자열인지 확인
if place == '':
    st.write('여행지를 입력해 주세요.')
else:
    st.write(f'{place} 여행을 준비합니다.')


# 3. Number Input 실습
st.title('3. Number Input 실습')

# 나이 입력
age = st.number_input(
    label='나이를 입력해 주세요.',
    min_value=10,
    max_value=100,
    value=30,
    step=5
)

# min_value : 최솟값
# max_value : 최댓값
# value     : 기본값
# step      : 증가 단위
# format    : 숫자 표시 형식
# 반환값    : 정수(int) 또는 실수(float)

st.write('입력한 나이:', age)


# 4. 상품 구매 금액 계산
st.title('4. 상품 구매 금액 계산')

# 상품 가격
price = st.number_input(
    '상품 가격',
    min_value=0,
    value=10000,
    step=1000
)

# 구매 수량
quantity = st.number_input(
    '구매 수량',
    min_value=1,
    value=1,
    step=1
)

# 총 구매 금액 계산
total = price * quantity

st.subheader('구매 결과')

# :, : 천 단위 구분 기호 표시
st.write(f'상품 가격: {price:,}원')
st.write(f'구매 수량: {quantity}개')

# st.metric() : 주요 수치 표시
st.metric('총 구매 금액', f'{total:,}원')