import streamlit as st


# 1. Checkbox 실습
st.title('1. Checkbox 실습')

# 체크박스 생성
agree = st.checkbox('개인정보 수집에 동의합니다.')

# st.checkbox() : 체크박스 생성
# 체크하면 True, 체크하지 않으면 False 반환

if agree:
    st.write('동의해 주셔서 감사합니다.')
else:
    st.write('개인정보 수집 동의가 필요합니다.')


# 2. Radio 실습
st.title('2. Radio 실습')

# 여러 항목 중 하나를 선택
mbti = st.radio(
    '당신의 MBTI는 무엇인가요?',
    ('ISTJ', 'ENFP', '선택지 없음')
)

# 선택값에 따른 결과
if mbti == 'ISTJ':
    st.write('당신은 현실주의자 유형이다.')
elif mbti == 'ENFP':
    st.write('당신은 활동가 유형이다.')
else:
    st.write('선택된 유형이 없다.')


# 3. Selectbox 실습
st.title('3. Selectbox 실습')

# 드롭다운 목록에서 하나를 선택
mbti = st.selectbox(
    '당신의 MBTI는 무엇인가요?',
    ('ISTJ', 'ENFP', '선택지 없음'),
    index=2
)

# index=2 : 세 번째 항목을 기본값으로 설정
st.write('선택한 유형:', mbti)


# 4. Multiselect 실습
st.title('4. Multiselect 실습')

# 여러 과일 선택
options = st.multiselect(
    '좋아하는 과일을 선택하세요.',
    ['망고', '오렌지', '사과', '바나나'],
    default=['망고', '오렌지']
)

# label   : 사용자에게 보여줄 질문
# options : 선택 가능한 항목
# default : 기본 선택 항목
# 반환값  : 선택된 항목들의 리스트

st.write('선택한 과일:', options)


# Multiselect 응용
st.subheader('좋아하는 음식 선택')

foods = st.multiselect(
    '좋아하는 음식을 선택하세요.',
    ['김치찌개', '불고기', '비빔밥', '냉면', '돈가스']
)

if len(foods) > 0:
    st.write('선택한 음식의 개수:', len(foods))
    st.write('선택한 음식:', foods)
else:
    st.write('선택된 음식이 없습니다.')