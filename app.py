import streamlit as st
import random

st.set_page_config(page_title="저녁 뭐먹지?", page_icon="🍽️")
st.title("배고픈 저녁, 오늘의 메뉴는?")
st.divider()
st.header("저녁, 이제 고민하지 말고 뽑기로 뽑자! 🍽️")
button_1 = st.button("한식")
button_2 = st.button("양식")
button_3 = st.button("중식")

korean_dinner = [
    "김치찌개",
    "된장찌개",
    "불고기",
    "제육볶음",
    "갈비찜",
    "비빔밥",
    "순두부찌개",
    "삼겹살",
    "닭갈비",
    "오징어볶음"
]
western_dinner = [
    "피자",
    "파스타",
    "함박스테이크",
    "리조또",
    "치킨 알프레도",
    "까르보나라",
    "비프 스튜",
    "샐러드",
    "로스트 치킨",
    "미트볼 스파게티"
]
chinese_dinner = [
    "짜장면",
    "짬뽕",
    "탕수육",
    "마라탕",
    "볶음밥",
    "양장피",
    "유린기",
    "팔보채",
    "깐풍기",
    "딤섬"
]

if button_1:
    picked_number = random.randint(0, 9)
    st.subheader(f"🎉 오늘의 저녁은 {korean_dinner[picked_number]}! 🎉")
if button_2:
    picked_number = random.randint(0, 9)
    st.subheader(f"🎉 오늘의 저녁은 {western_dinner[picked_number]}! 🎉")
if button_3:
    picked_number = random.randint(0, 9)
    st.subheader(f"🎉 오늘의 저녁은 {chinese_dinner[picked_number]}! 🎉")

st.divider()

st.header("디저트도 먹을까? 🍽️")
dessert=st.button("디저트")
desserts = [
    "초콜릿 케이크",
    "치즈 케이크",
    "타르트",
    "마카롱",
    "아이스크림",
    "푸딩",
    "브라우니",
    "과일 샐러드",
    "젤리",
    "크림빵"
]
if dessert:
    dessert_number = random.randint(0, 9)
    st.subheader(f"디저트로 {desserts[dessert_number]} 어때요? :cake:")
