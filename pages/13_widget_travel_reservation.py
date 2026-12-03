# 실습 요구사항
# 1) 여행지를 입력하지 않고 신청 버튼을 클릭한다.
# 2) 여행지를 입력하고 다시 신청한다.
# 3) 출발일과 도착일을 잘못 지정해 본다.
# 4) 개인정보 동의 여부에 따라 결과가 달라지는지 확인한다.
# 5) 정상적으로 신청한 후 CSV 파일을 다운로드한다.

import streamlit as st
import pandas as pd
from datetime import date, timedelta


# 페이지 제목
st.title('여행 예약 신청 프로그램 :airplane:')
st.caption('Streamlit Input Widgets 종합 실습')

st.divider()


# 1. 여행 정보
st.header('1. 여행 정보')

# 여행지 문자열 입력
place = st.text_input(
    '여행지를 입력하세요.',
    placeholder='예: 일본 도쿄'
)

# 여행 인원 입력
people = st.number_input(
    '여행 인원',
    min_value=1,
    max_value=20,
    value=2,
    step=1
)


# 2. 여행 유형
st.header('2. 여행 유형')

# 하나의 항목 선택
# horizontal=True : 선택 항목을 가로로 배치
travel_type = st.radio(
    '여행 유형을 선택하세요.',
    ['자유여행', '패키지여행', '출장'],
    horizontal=True
)

# 교통수단 선택
transport = st.selectbox(
    '교통수단을 선택하세요.',
    ['비행기', '기차', '버스', '자동차']
)


# 3. 여행 희망 활동
st.header('3. 여행 희망 활동')

activities = st.multiselect(
    '여행 중 하고 싶은 활동을 선택하세요.',
    ['관광', '쇼핑', '맛집 탐방', '휴양', '문화 체험']
)


# 4. 여행 기간
st.header('4. 여행 기간')

# 오늘 날짜 반환
today = date.today()

# timedelta(days=7) : 오늘로부터 7일 후
# min_value=today : 오늘 이전 날짜는 선택 불가
start_date = st.date_input(
    '출발 날짜',
    value=today + timedelta(days=7),
    min_value=today
)

end_date = st.date_input(
    '도착 날짜',
    value=today + timedelta(days=10),
    min_value=today
)


# 5. 여행 예산
st.header('5. 여행 예산')

budget = st.slider(
    '1인당 여행 예산 (만원)',
    min_value=10,
    max_value=500,
    value=100,
    step=10
)


# 6. 개인정보 동의
st.header('6. 개인정보 동의')

agree = st.checkbox(
    '개인정보 수집 및 이용에 동의합니다.'
)


# 7. 예약 신청
st.divider()

# type='primary' : 주요 버튼 강조
if st.button('여행 예약 신청', type='primary'):

    # strip() : 문자열 앞뒤의 공백 제거
    if place.strip() == '':
        st.error('여행지를 입력하세요.')

    # 출발 날짜와 도착 날짜 비교
    elif end_date < start_date:
        st.error('도착 날짜는 출발 날짜 이전일 수 없습니다.')

    # 개인정보에 동의하지 않은 경우
    elif not agree:
        st.warning('개인정보 수집에 동의해야 합니다.')

    else:
        st.success('여행 예약 신청이 완료되었습니다! :tada:')

        # 예약 결과 출력
        st.subheader('예약 신청 결과')

        st.write('여행지:', place)
        st.write('여행 인원:', people, '명')
        st.write('여행 유형:', travel_type)
        st.write('교통수단:', transport)
        st.write('여행 활동:', activities)
        st.write('출발 날짜:', start_date)
        st.write('도착 날짜:', end_date)
        st.write('1인당 예산:', budget, '만원')

        # DataFrame 생성
        # join() : 리스트의 문자열을 하나의 문자열로 연결
        result = pd.DataFrame({
            '여행지': [place],
            '여행 인원': [people],
            '여행 유형': [travel_type],
            '교통수단': [transport],
            '여행 활동': [', '.join(activities)],
            '출발 날짜': [start_date],
            '도착 날짜': [end_date],
            '1인당 예산': [budget]
        })

        # DataFrame을 CSV 형식으로 변환
        # utf-8-sig : Excel에서 한글 깨짐 방지에 도움
        result_csv = result.to_csv(index=False).encode('utf-8-sig')

        # 예약 결과 다운로드
        st.download_button(
            label='예약 결과 CSV 다운로드',
            data=result_csv,
            file_name='travel_reservation.csv',
            mime='text/csv',
            on_click='ignore'
        )