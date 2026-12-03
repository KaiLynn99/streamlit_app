import streamlit as st

st.title('3_text_code_latex.py')


# 1. 코드 출력
# code() : 소스 코드를 코드 블록으로 출력
# language : 코드의 언어 지정 (문법 강조)

st.title('1. 코드 출력')

sql_code = '''
SELECT
    department,
    AVG(salary) AS avg_salary
FROM employees
GROUP BY department;
'''

st.code(sql_code, language='sql')


# 2. 수학 수식 출력
# latex() : LaTeX 문법을 이용해 수학 수식 출력
# r : 역슬래시(\)를 그대로 처리하는 raw string

st.title('2. 수학 수식 출력')

# LaTeX 주요 문법
# \frac{a}{b} : 분수
# \sqrt{x}   : 제곱근
# \sum       : 합계
# \bar{x}    : x 위에 가로선
# \sigma     : 시그마(σ)
# ^          : 위 첨자
# _          : 아래 첨자

# 피타고라스 정리
st.latex(r'a^2 + b^2 = c^2')

# 평균
st.latex(r'\bar{x} = \frac{1}{n}\sum_{i=1}^{n}x_i')

# 모표준편차
st.latex(
    r'\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\mu)^2}'
)