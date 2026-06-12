import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# 페이지 기본 설정
st.set_page_config(page_title="경덕초등학교 환경소양 측정 시스템", layout="wide")

# -------------------------------------------------------------------------
# [요청 3, 4] 메인 화면 상단 헤더 표기 및 출처 문구 수정
# -------------------------------------------------------------------------
st.markdown("<h1 style='text-align: center; color: #2A9D8F;'>🏫 경덕초등학교 환경소양 측정 시스템</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.05em; color: #444;'>설문도구는 다음 논문을 참고하여 제작함(*남미리 · 강진영 · 김정훈 · 김찬국 (초등학생용 환경소양 측정도구 개발, 2021))</p>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 0.85em; color: #999; font-style: italic;'>본 프로그램은 Google Gemini(제미나이) AI를 활용하여 작성되었습니다.</p>", unsafe_allow_html=True)
st.markdown("---")

# -------------------------------------------------------------------------
# [요청 2, 4] 가짜 데이터 제거 및 순수 데이터 저장소 초기화
# -------------------------------------------------------------------------
if "db" not in st.session_state:
    # 임의의 가상 데이터를 일절 생성하지 않고 완전 빈 상태로 시작합니다.
    st.session_state.db = pd.DataFrame(columns=["학생 식별자", "학년", "반", "번호", "차수"])

KNOWLEDGE_ANSWERS = {
    "Q1": 2, "Q2": 3, "Q3": 3, "Q4": 2, "Q5": 1,
    "Q6": ["1", "4"], "Q7": ["2", "4"], "Q8": ["2", "4"]
}

# 정답 채점 및 100점 만점 환산 함수
def score_knowledge(row):
    score = 0
    for i in range(1, 6):
        if row[f"지식_Q{i}"] == KNOWLEDGE_ANSWERS[f"Q{i}"]: score += 1
    for i in range(6, 9):
        ans_list = str(row[f"지식_Q{i}"]).split(",")
        if sorted(ans_list) == sorted(KNOWLEDGE_ANSWERS[f"Q{i}"]): score += 1
    return (score / 8) * 100

# 사이드바 메뉴 구성
menu = st.sidebar.radio("원하는 메뉴를 선택하세요", ["📝 학생용 설문조사 입력", "📊 교사용 결과 분석 대시보드"])

# -------------------------------------------------------------------------
# 학생용 설문조사 입력 화면
# -------------------------------------------------------------------------
if menu == "📝 학생용 설문조사 입력":
    st.subheader("🌱 학생용 환경소양 조사지")
    st.write("안내에 따라 본인의 학년, 반, 번호를 정확히 선택하고 입력해 주세요.")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        s_grade = st.selectbox("학년", [1, 2, 3, 4, 5, 6], index=3)
    with col2:
        s_class = st.number_input("반", min_value=1, max_value=15, value=1, step=1)
    with col3:
        s_num = st.number_input("번호", min_value=1, max_value=60, value=1, step=1)
    with col4:
        s_round = st.radio("제출 차수", ["1차 (4월)", "2차 (9월)"], horizontal=True)

    student_id = f"{s_grade}학년 {s_class}반 {s_num}번"
    
    st.markdown("---")
    answers = {}
    
    with st.form("survey_form"):
        st.markdown("#### [1] 환경지식 영역")
        answers["지식_Q1"] = st.radio("1. 환경에 관한 다음 설명 중, 가장 적절한 것은?", [1, 2, 3, 4], format_func=lambda x: ["① 동물과 식물은 흙, 공기, 물 등과 서로 관련이 없다.", "② 우리가 관계를 맺고 있는 주변의 모든 것은 환경이다.", "③ 환경에서 흙, 공기, 물 등은 서로 영향을 주고받지 않는다.", "④ 환경은 동물이나 식물과 같이 살아있는 생물 사이의 관계를 의미한다."][x-1])
        answers["지식_Q2"] = st.radio("2. 우리 생활과 자연환경의 관계에 대한 설명이다. 다음 중 가장 적절한 것은?", [1, 2, 3, 4], format_func=lambda x: ["① 우리의 생활 방식이 편리하게 바뀌어도, 자연환경은 그대로 유지된다.", "② 자연환경의 변화는 우리의 소비나 생활 방식에 영향을 미치지 않는다.", "③ 우리 지역에 도로나 건물이 새로 생기면 그 영향으로 자연환경도 바뀐다.", "④ 옛날에 사람들은 자연환경의 영향을 많이 받았으나, 오늘날 우리는 기술이 발전하여 영향을 받지 않고 살 수 있다."][x-1])
        answers["지식_Q3"] = st.radio("3. 우리가 살아가는 환경에 관한 설명이다. 다음 중 가장 적절한 것은?", [1, 2, 3, 4], format_func=lambda x: ["① 우리는 생활의 불편함을 겪지 않고도 모든 환경문제를 해결할 수 있다.", "② 석탄·석유와 같은 자원은 우리가 살아가는데 필요한 만큼 끊임없이 얻을 수 있다.", "③ 환경은 우리가 살아가는 기초가 되기 때문에 우리는 환경과 조화롭게 살아야 한다.", "④ 과학기술이 발전하여 환경문제의 원인과 결과를 알면, 모든 환경문제를 해결할 수 있다."][x-1])
        answers["지식_Q4"] = st.radio("4. 다음 환경문제와 그 문제를 해결하기 위한 노력을 연결한 것으로 가장 적절한 것은?", [1, 2, 3, 4], format_func=lambda x: ["① 열대 우림 파괴를 막기 위해 양치질할 때 컵을 사용한다.", "② 우리 학교 쓰레기를 줄이기 위해서 친구들과 환경캠페인을 한다.", "③ 맑은 물을 오염시키지 않기 위해 실내온도를 적정온도에 맞춘다.", "④ 바다 쓰레기를 줄이기 위해 사용하지 않는 전자제품의 플러그를 뽑는다."][x-1])
        answers["지식_Q5"] = st.radio("5. 다음 행동 중 자연환경에 긍정적인 영향을 주는 행동으로 가장 적절한 것은?", [1, 2, 3, 4], format_func=lambda x: ["① 쓰레기를 줄이기 위해 포장이 적게 된 물건을 구매한다.", "② 밝은 실내 환경을 위해 환한 낮에도 전등을 밝게 켜둔다.", "③ 화장실에서 손을 말리기 위해 손수건보다 화장지를 사용한다.", "④ 학교처럼 여러 사람이 사용하는 곳에서는 쾌적함을 위해 에너지를 마음껏 사용한다."][x-1])
        
        st.caption("※ 아래 6~8번 문항은 알맞은 정답을 '2가지' 선택하세요.")
        q6_ans = st.multiselect("6. 기후변화를 막는 방법 중 가장 적절한 2가지를 고르면?", ["1", "2", "3", "4"], format_func=lambda x: {"1": "① 자가용보다는 대중교통을 이용한다.", "2": "② 방이나 교실 문을 열어 환기를 잘 시킨다.", "3": "③ 공기청정기를 사용하여 미세먼지를 걸러낸다.", "4": "④ 우리 지역에서 기른 재료로 만든 음식을 먹는다."}[x])
        answers["지식_Q6"] = ",".join(sorted(q6_ans))
        q7_ans = st.multiselect("7. 인간 활동의 영향으로 발생하는 환경문제에 관한 설명 중 가장 적절한 2가지를 고르면?", ["1", "2", "3", "4"], format_func=lambda x: {"1": "① 물을 낭비하면 여름철 홍수가 자주 일어난다.", "2": "② 석탄·석유를 많이 사용하면 지구의 온도가 올라간다.", "3": "③ 태양광 발전소가 늘어나면 미세먼지 문제가 심각해진다.", "4": "④ 생물이 살아가는 곳이 파괴되면 생물의 종류가 줄어든다."}[x])
        answers["지식_Q7"] = ",".join(sorted(q7_ans))
        q8_ans = st.multiselect("8. 쓰레기를 처리하는 방법 중 가장 적절한 2가지를 고르면?", ["1", "2", "3", "4"], format_func=lambda x: {"1": "① 전국의 쓰레기를 한곳에 모아 한꺼번에 처리한다.", "2": "② 다시 사용 가능한 유리병은 되돌려주고 돈을 받는다.", "3": "③ 집에서 태울 수 있는 쓰레기는 각자가 태워서 처리한다.", "4": "④ 페트병을 버릴 때는 병에 부착된 비닐과 페트병을 따로 분리하여 버린다."}[x])
        answers["지식_Q8"] = ",".join(sorted(q8_ans))

        st.markdown("#### [2] 환경정서 영역 (5점 만점)")
        for i, q in enumerate(["나는 자연의 소리를 들으면 기분이 좋아진다.", "나는 산이나 바다 같은 자연이 좋다.", "나는 사람들이 분리배출하지 않고 버리면 마음이 불편하다.", "멸종위기 동식물이 사는 곳은 개발보다 그대로 지키는 것이 낫다.", "환경 보호를 위해 내 생활이 조금 불편해져도 괜찮다.", "과학기술 발달만으로 기후변화를 모두 해결할 수 없다고 생각한다.", "내가 분리배출을 잘하면 지역 환경 개선에 도움이 될 것이다.", "나는 우리가 겪고 있는 환경문제를 해결할 책임이 있다.", "나는 가족이나 친구가 에너지 절약을 실천하도록 도울 수 있다.", "환경문제 해결을 위해 함께 노력한다면 더 좋은 결과를 얻을 것이다."], 9):
            answers[f"정서_Q{i}"] = st.slider(f"{i}. {q}", 1, 5, 3)

        st.markdown("#### [3] 환경실천 영역 (5점 만점 실천 의지)")
        for i, q in enumerate(["나는 물을 사용하지 않을 경우 수도꼭지를 잠글 것이다.", "나는 음식물 쓰레기가 적게 나오도록 노력할 것이다.", "나는 부모님께 조금 비싸더라도 친환경 제품을 구매하자고 할 것이다.", "나는 물건을 살 때 꼭 필요한 것인지 충분히 따져볼 것이다.", "나는 주변 사람들에게 대중교통을 이용하도록 이야기할 것이다.", "나는 환경에 관한 책이나 인터넷 등을 찾아볼 것이다.", "나는 친구들에게 환경 캠페인에 함께 참여하자고 할 것이다.", "나는 학급회의에서 환경문제를 적극적으로 이야기할 것이다.", "나는 지역 환경문제를 발견한다면 시청이나 구청에 알릴 것이다.", "미래에 내가 투표하게 된다면 환경을 위해 노력하는 후보에게 투표하겠다."], 19):
            answers[f"실천_Q{i}"] = st.slider(f"{i}. {q}", 1, 5, 3)

        submitted = st.form_submit_button("응답종료")
        if submitted:
            new_data = {"학생 식별자": student_id, "학년": s_grade, "반": s_class, "번호": s_num, "차수": s_round}
            new_data.update(answers)
            new_df = pd.DataFrame([new_data])
            
            # [요청 1] 동일 학생이 같은 차수를 다시 입력했을 경우 기존 데이터 삭제 처리(덮어쓰기)
            if not st.session_state.db.empty:
                dup_condition = (st.session_state.db["학생 식별자"] == student_id) & (st.session_state.db["차수"] == s_round)
                if dup_condition.any():
                    st.session_state.db = st.session_state.db[~dup_condition]
                    st.info("💡 기존에 입력되었던 해당 차수의 응답을 삭제하고 최신 응답으로 대체합니다.")
            
            st.session_state.db = pd.concat([st.session_state.db, new_df], ignore_index=True)
            st.success(f"🎉 {student_id}의 {s_round} 응답 내용이 정상 저장되었습니다!")

# -------------------------------------------------------------------------
# 교사용 결과 분석 대시보드 (100% 실데이터 연동)
# -------------------------------------------------------------------------
else:
    df = st.session_state.db.copy()
    
    # [요청 2, 4] 데이터가 아예 없을 때의 예외 처리
    if df.empty:
        st.warning("📊 현재 수합된 실제 학생 데이터가 존재하지 않습니다. 학생용 설문조사 입력을 먼저 진행해 주세요.")
    else:
        df["지식_점수"] = df.apply(score_knowledge, axis=1)
        df["정서_평균"] = df[[f"정서_Q{i}" for i in range(9, 19)]].mean(axis=1)
        df["실천_평균"] = df[[f"실천_Q{i}" for i in range(19, 29)]].mean(axis=1)

        tab1, tab2 = st.tabs(["👥 1. 전체 데이터 종합 분석", "👤 2. 학생별 개별 향상도 분석"])

        # ---------------------------------------------------------------------
        # Tab 1: 전체 데이터 종합 분석 화면
        # ---------------------------------------------------------------------
        with tab1:
            st.subheader("📊 학교 전체 환경소양 분석 결과 (실제 제출 기준)")
            
            # 1차와 2차를 모두 완료한 정당한 비교 쌍만 추출
            paired_students = df.groupby("학생 식별자").filter(lambda x: len(x["차수"].unique()) == 2)
            actual_paired_count = len(paired_students) // 2
            
            st.markdown(f"**📈 현재 설문조사에 참여한 누적 학생 수:** {df['학생 식별자'].nunique()}명 (총 제출 건수: {len(df)}건)")
            st.markdown(f"**🔗 1차(4월) 및 2차(9월)를 모두 완료하여 매칭된 학생 수:** {actual_paired_count}명")
            
            # 1차 또는 2차 데이터가 하나라도 있으면 그래프 표시 시도
            summary = df.groupby("차수")[["지식_점수", "정서_평균", "실천_평균"]].mean().reset_index()
            
            # 동적 그래프 그리기 (실제 존재하는 차수만 차트에 추가)
            fig_all = go.Figure()
            colors = {"1차 (4월)": "#A2D2FF", "2차 (9월)": "#2A9D8F"}
            
            for r_name in summary["차수"].unique():
                r_df = summary[summary["차수"] == r_name]
                fig_all.add_trace(go.Bar(
                    x=["환경지식 점수", "환경정서 점수(x20)", "환경실천 점수(x20)"],
                    y=[r_df["지식_점수"].values[0], r_df["정서_평균"].values[0]*20, r_df["실천_평균"].values[0]*20],
                    name=r_name,
                    marker_color=colors.get(r_name, "#FFAAA6")
                ))
            st.plotly_chart(fig_all, use_container_width=True)
            
            # [요청 2] 1차와 2차가 모두 존재할 때만 비교 향상도 점수를 출력
            if "1차 (4월)" in summary["차수"].values and "2차 (9월)" in summary["차수"].values:
                pk1 = summary[summary["차수"] == "1차 (4월)"]["지식_점수"].values[0]
                pk2 = summary[summary["차수"] == "2차 (9월)"]["지식_점수"].values[0]
                pd1 = summary[summary["차수"] == "1차 (4월)"]["정서_평균"].values[0]
                pd2 = summary[summary["차수"] == "2차 (9월)"]["정서_평균"].values[0]
                pp1 = summary[summary["차수"] == "1차 (4월)"]["실천_평균"].values[0]
                pp2 = summary[summary["차수"] == "2차 (9월)"]["실천_평균"].values[0]
                
                col1, col2, col3 = st.columns(3)
                col1.metric("💡 전체 지식 성취도 평균", f"{pk2:.1f}점", f"{pk2-pk1:+.1f}점 (사전: {pk1:.1f}점)")
                col2.metric("❤️ 전체 정서 공감도 평균", f"{pd2:.2f}점", f"{pd2-pd1:+.2f}점 (사전: {pd1:.2f}점)")
                col3.metric("🏃 전체 실천 의지력 평균", f"{pp2:.2f}점", f"{pp2-pp1:+.2f}점 (사전: {pp1:.2f}점)")
                
                st.markdown("### 🎯 종합 분석 결과 결론")
                st.success(
                    f"수합된 실데이터 종합 분석 결과, 환경지식 지표는 사전 대비 **{pk2-pk1:+.1f}점** 변동하였으며, "
                    f"정서 평가는 **{pd2-pd1:+.2f}점**, 실천 의지는 **{pp2-pp1:+.2f}점** 변동 양상을 보이고 있습니다."
                )
            else:
                st.info("ℹ️ 현재 1차(4월) 혹은 2차(9월) 중 한쪽 차수의 데이터만 입력되어 있어, 종합 향상도 지표 비교 수치는 출력이 제한됩니다. 두 차수의 입력이 모두 누적되면 비교 지표가 활성화됩니다.")

        # ---------------------------------------------------------------------
        # Tab 2: 학생별 개별 향상도 분석 화면
        # ---------------------------------------------------------------------
        with tab2:
            st.subheader("🔍 특정 학생 개별 성장도 및 향상도 추적")
            
            c_grade = st.selectbox("학년 선택", sorted(df["학년"].unique()))
            c_class = st.selectbox("반 선택", sorted(df[df["학년"]==c_grade]["반"].unique()))
            c_num = st.number_input("번호 입력", min_value=1, max_value=60, value=1)
            
            target_id = f"{c_grade}학년 {c_class}반 {c_num}번"
            student_data = df[df["학생 식별자"] == target_id].sort_values("차수")
            
            st.markdown(f"### 📍 데이터 분석 대상: `{target_id}`")
            rounds_submitted = student_data["차수"].tolist()
            
            # [요청 2] 2차(9월)를 제출하지 않은 경우 비교를 원천 차단
            if "1차 (4월)" in rounds_submitted and "2차 (9월)" not in rounds_submitted:
                st.error("⚠️ [데이터 미완성] 이 학생은 1차(4월) 데이터만 존재하며, 아직 2차(9월) 조사를 완료하지 않았습니다.")
                st.warning("👉 2차(9월) 설문조사 입력이 완료되기 전까지는 향상도 그래프 및 비교 코멘트가 출력되지 않습니다.")
                st.write("📋 현재 입력된 1차(4월) 기본 점수:")
                st.dataframe(student_data[["차수", "지식_점수", "정서_평균", "실천_평균"]], use_container_width=True)
                
            elif "1차 (4월)" in rounds_submitted and "2차 (9월)" in rounds_submitted:
                s_pk1 = student_data[student_data["차수"]=="1차 (4월)"]["지식_점수"].values[0]
                s_pk2 = student_data[student_data["차수"]=="2차 (9월)"]["지식_점수"].values[0]
                s_pd1 = student_data[student_data["차수"]=="1차 (4월)"]["정서_평균"].values[0]
                s_pd2 = student_data[student_data["차수"]=="2차 (9월)"]["정서_평균"].values[0]
                s_pp1 = student_data[student_data["차수"]=="1차 (4월)"]["실천_평균"].values[0]
                s_pp2 = student_data[student_data["차수"]=="2차 (9월)"]["실천_평균"].values[0]
                
                fig_ind = go.Figure()
                fig_ind.add_trace(go.Bar(x=["지식 점수 (100점)", "정서 평균 (5점)", "실천 평균 (5점)"], y=[s_pk1, s_pd1, s_pp1], name="1차 (4월)", marker_color="#FFC6FF"))
                fig_ind.add_trace(go.Bar(x=["지식 점수 (100점)", "정서 평균 (5점)", "실천 평균 (5점)"], y=[s_pk2, s_pd2, s_pp2], name="2차 (9월)", marker_color="#BDB2FF"))
                st.plotly_chart(fig_ind, use_container_width=True)
                
                st.markdown("#### 📝 이 학생만을 위한 항목별 성장 피드백 코멘트")
                k_diff = s_pk2 - s_pk1
                d_diff = s_pd2 - s_pd1
                p_diff = s_pp2 - s_pp1
                
                k_txt = f"**{k_diff:+.1f}점** 변동함." if k_diff != 0 else "점수 변동 없음."
                d_txt = f"**{d_diff:+.2f}점** 변동함." if d_diff != 0 else "점수 변동 없음."
                p_txt = f"**{p_diff:+.2f}점** 변동함." if p_diff != 0 else "점수 변동 없음."

                st.info(f"📍 **[환경지식 영역]** 사전 대비 {k_txt}\n\n📍 **[환경정서 영역]** 사전 대비 {d_txt}\n\n📍 **[환경실천 영역]** 사전 대비 {p_txt}")
            else:
                st.info("조회된 실제 데이터가 없습니다. 학생의 학년, 반, 번호를 확인해 주세요.")