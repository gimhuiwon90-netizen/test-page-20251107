import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="주사위 굴리기", page_icon="🎲")

st.title("🎲 기본 주사위 굴리기")
st.write("간단한 주사위 굴리기 앱입니다. 사이드바에서 설정 후 '굴리기'를 눌러보세요.")

# 사이드바 설정
st.sidebar.header("설정")
dice_count = st.sidebar.slider("주사위 개수", min_value=1, max_value=10, value=2)
sides = st.sidebar.selectbox("면 개수", options=[4, 6, 8, 10, 12, 20], index=1)
seed = st.sidebar.number_input("랜덤 시드 (0이면 자동)", value=0, step=1)

# 세션 상태 초기화
if "history" not in st.session_state:
    st.session_state.history = []
    st.session_state.last_results = []
    st.session_state.last_total = None

def _roll_dice():
    # seed가 0이 아니면 고정 시드를 사용. 동일한 시드로 여러 번 굴리면 같은 결과가 나오므로
    # 히스토리 길이를 더해 약간 변화를 줄 수 있음(선택적).
    if int(seed) != 0:
        random.seed(int(seed) + len(st.session_state.history))
    results = [random.randint(1, sides) for _ in range(dice_count)]
    total = sum(results)
    st.session_state.history.append(total)
    st.session_state.last_results = results
    st.session_state.last_total = total

# 버튼들
col1, col2 = st.columns([1, 1])
with col1:
    if st.button("굴리기"):
        _roll_dice()
with col2:
    if st.button("기록 초기화"):
        st.session_state.history = []
        st.session_state.last_results = []
        st.session_state.last_total = None

# 결과 표시
st.subheader("최근 굴림")
if st.session_state.last_results:
    cols = st.columns(len(st.session_state.last_results))
    for i, val in enumerate(st.session_state.last_results):
        with cols[i]:
            st.metric(f"주사위 {i+1}", f"{val} / {sides}")
    st.write(f"총합: **{st.session_state.last_total}**")
else:
    st.write("아직 굴리지 않았습니다. 사이드바에서 설정 후 '굴리기'를 눌러 시작하세요.")

# 히스토리 시각화
st.subheader("총합 히스토리")
if st.session_state.history:
    df = pd.DataFrame({"total": st.session_state.history})
    counts = df["total"].value_counts().sort_index()
    st.bar_chart(counts)
    st.write("최근 기록 (최대 20개):", st.session_state.history[-20:])
else:
    st.write("기록이 없습니다.")
