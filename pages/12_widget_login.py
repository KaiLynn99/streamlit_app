import streamlit as st


st.title('로그인 폼')

# 화면을 2개의 열로 분할
c1, c2 = st.columns(2)

# 첫 번째 열 : 아이디 입력
with c1:
    user_id = st.text_input('ID:')

# 두 번째 열 : 비밀번호 입력
with c2:
    user_pw = st.text_input(
        'PW:',
        type='password'
    )

# 로그인 버튼
login_btn = st.button('로그인')

# 로그인 검증용 아이디 및 비밀번호
db_id = 'admin'
db_pw = '1234'

# 로그인 버튼 클릭 여부 확인
if login_btn:
    # 아이디와 비밀번호가 모두 일치하는지 확인
    if user_id == db_id and user_pw == db_pw:
        st.toast(f'{user_id}님 반갑습니다.')
    else:
        st.toast('아이디/비밀번호를 확인하세요.')