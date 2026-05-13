import streamlit as st

# 페이지 설정
st.set_page_config(page_title="장소별 음악 추천", page_icon="🎵")

# 앱 제목 및 소개
st.title("📍 어디 계신가요? 상황별 음악 추천")
st.subheader("지금 계신 장소에 딱 맞는 음악을 골라드릴게요.")

# 1. 장소 데이터 정의 (장소: [추천 장르, 유튜브 검색 키워드])
place_data = {
    "☕ 카페": ["Lo-fi, Jazz", "cafe lofi jazz music"],
    "🏋️ 체육관": ["Phonk, EDM, Hip-hop", "gym motivation workout music"],
    "🚗 드라이브": ["City Pop, Synthwave", "driving city pop music"],
    "🏠 내 방 (휴식)": ["Acoustic, Indie", "relaxing acoustic indie music"],
    "🏢 사무실/공부": ["Deep Focus, Classical", "focus study music no vocals"],
    "🌳 산책/공원": ["Folks, Bright Pop", "walking in the park happy music"]
}

# 2. 사용자 선택
selected_place = st.selectbox("현재 장소를 선택하세요:", list(place_data.keys()))

if selected_place:
    genre, keyword = place_data[selected_place]
    
    st.divider()
    
    # 3. 결과 출력
    st.markdown(f"### 추천 장르: **{genre}**")
    st.write(f"'{selected_place}'의 분위기에 맞춘 선곡입니다. 아래 링크에서 바로 감상해보세요!")
    
    # 유튜브 검색 링크 생성
    search_url = f"https://www.youtube.com/results?search_query={keyword.replace(' ', '+')}"
    
    # 버튼 디자인
    st.link_button(f"📺 {selected_place} 플레이리스트 듣기", search_url)

    # (옵션) 비디오 임베딩 - 예시로 특정 키워드에 대한 안내 메시지
    st.info("Tip: 유튜브 검색 결과 중 가장 마음에 드는 리스트를 골라보세요.")
