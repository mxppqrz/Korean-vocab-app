import streamlit as st

st.set_page_config(page_title="Korean Vocab List", layout="wide", page_icon=":material/star:")

sample = """'블랙핑크' 지수와 NCT, 베이비몬스터 등이 내년 '코첼라' 무대에 오른다.

'코첼라 밸리 뮤직 앤드 아츠 페스티벌'(이하 '코첼라' 측은 11일(한국시간) 공식 홈페이지에 2027년 공연 아티스트 라인업을 발표했다.

먼저, '블랙핑크' 지수가 내년 4월 9일과 11일 무대에 선다. 지난 2019년과 2023년 블랙핑크 완전체로 '코첼라'에 참석한 바 있다. 이번에는 솔로 아티스트로 첫 무대를 펼친다.

NCT가 바통을 이어받는다. 4월 10일과 17일 무대에 오를 예정이다. 첫 '코첼라' 출연이다. 라인업에는 별도의 유닛명 없이 'NCT'로 표기돼 있다.

베이비몬스터도 공연 라인업에 이름을 올렸다. 한국 출신 DJ 겸 프로듀서 페기 구와 판소리 기반 밴드 이날치도 합류했다.

글로벌 라인업도 눈길을 끈다. 두아 리파, 테임 임팔라, 시저(SZA)가 헤드라이너로 나선다. 팝스타 마돈나, 자라 라슨, 스티브 레이시 등도 출연한다.

한편 '코첼라'는 지난 1999년 시작된 미국의 대표적인 음악 축제다. 매년 캘리포니아주 인디오에서 열린다. 내년에는 4월 9~11일, 16~18일에 걸쳐 개최된다.
"""

st.title("How it works")
st.caption("This website summarizes Korean articles and creates a vocabulary list, including part of speeches and translations, to help beginners learn Korean.")

st.subheader("Getting started")
st.caption("Follow these steps.")


st.html("""
<style>
    .st-key-card {
        background-color: #FFCAE4;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #89235B;
    }
    .st-key-card2 {
            background-color: #FFCAE4;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #89235B;
        }

</style>
""")

c1 = st.container(key="card")
c1.markdown(f"Paste your Korean articles under the 'Article' text area.  \nTry this sample article:\n\n{sample}")
c2 = st.container(key="card2")
c2.write("Cusomize your preferred number of vocabularies on the sidebar.")