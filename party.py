import streamlit as st

# 1. 앱 제목 및 레이아웃 설정
st.set_page_config(page_title="학교 행사 K-POP 추천", page_icon="🎵")

st.title("🏫 학교 행사별 K-POP 추천 서비스")
st.markdown("현재 분위기에 딱 맞는 K-POP을 추천해 드립니다!")

# 2. 행사 데이터셋 (딕셔너리 형태)
# 실제 서비스 시에는 CSV나 DB에서 불러오는 방식으로 확장 가능합니다.
event_music = {
    "💃 축제 (장기자랑/공연)": [
        {"artist": "IVE", "title": "I AM", "desc": "화려한 고음과 퍼포먼스에 최적!"},
        {"artist": "NewJeans", "title": "Hype Boy", "desc": "청량한 분위기로 분위기 UP!"},
        {"artist": "LE SSERAFIM", "title": "UNFORGIVEN", "desc": "강렬한 안무가 필요할 때!"},
        {"artist": "Seventeen", "title": "손오공", "desc": "단체 칼군무로 무대를 압도하고 싶다면!"}
    ],
    "🏃 운동회 (응원/계주)": [
        {"artist": "부석순(BSS)", "title": "파이팅 해야지", "desc": "운동회 국룰 응원가!"},
        {"artist": "BTS", "title": "Idol", "desc": "에너지가 폭발하는 비트!"},
        {"artist": "ITZY", "title": "DALLA DALLA", "desc": "자신감 넘치는 응원 분위기!"},
        {"artist": "Stray Kids", "title": "특", "desc": "분위기를 뜨겁게 달굴 때!"}
    ],
    "🎓 졸업식/종업식 (감동)": [
        {"artist": "BTS", "title": "봄날 (Spring Day)", "desc": "친구들과의 추억을 회상하며..."},
        {"artist": "NewJeans", "title": "Ditto", "desc": "몽글몽글한 학창 시절 감성."},
        {"artist": "DAY6", "title": "한 페이지가 될 수 있게", "desc": "우리의 시작을 기념하는 곡!"},
        {"artist": "아이유", "title": "졸업하는 날", "desc": "가사가 너무나 찰떡인 노래."}
    ],
    "🍱 점심시간 (BGM)": [
        {"artist": "AKMU", "title": "Love Lee", "desc": "기분 좋게 밥 먹기 좋은 리듬!"},
        {"artist": "TWS", "title": "첫 만남은 계획대로 되지 않아", "desc": "설레는 학교 생활 분위기."},
        {"artist": "Riize", "title": "Get A Guitar", "desc": "힙하고 가볍게 듣기 좋은 곡."}
    ]
}

# 3. 사이드바 - 행사 선택
st.sidebar.header("설정")
selected_event = st.sidebar.selectbox("어떤 행사가 열리나요?", list(event_music.keys()))

# 4. 메인 화면 출력
st.subheader(f"📍 {selected_event} 추천 리스트")

# 선택된 행사의 곡들을 카드 형식으로 출력
for music in event_music[selected_event]:
    with st.container():
        col1, col2 = st.columns([1, 4])
        with col1:
            st.info(f"🎤 {music['artist']}")
        with col2:
            st.write(f"**{music['title']}**")
            st.caption(music['desc'])
        st.divider()

# 5. 하단 팁
st.info("💡 팁: 유튜브 링크를 연결하거나 앨범 커버를 추가하면 더 멋진 앱이 됩니다!")
