import streamlit as st
from core.theme import setup

# 공통 디자인 및 초기 설정
setup()

# ==========================================
# HOME PAGE DESIGN
# ==========================================

st.markdown("""
<style>

/* 메인 화면 여백 */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* 메인 제목 */
.hero-title {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 32px;
    font-weight: 700;
    color: #9de9dc;
    letter-spacing: 1px;
    margin-top: 28px;
    margin-bottom: 12px;
}

/* 메인 설명 */
.hero-description {
    font-family: 'Malgun Gothic', sans-serif;
    color: #a6c5c3;
    font-size: 15px;
    line-height: 1.9;
    margin-bottom: 28px;
}

/* 섹션 제목 */
.section-label {
    font-family: 'Consolas', monospace;
    color: #65d9c3;
    font-size: 13px;
    letter-spacing: 3px;
    margin-top: 20px;
    margin-bottom: 16px;
}

/* 실험실 카드 */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #092326;
    border-radius: 12px;
    border-color: #254548 !important;
    transition: all 0.2s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    background: #0d3033;
    border-color: #65d9c3 !important;
}

/* 카드 제목 */
.lab-title {
    font-family: 'Consolas', monospace;
    color: #9de9dc;
    font-size: 23px;
    font-weight: 700;
    margin-top: 8px;
    margin-bottom: 10px;
}

/* 카드 아이콘 */
.lab-icon {
    font-size: 30px;
    margin-bottom: 5px;
}

/* 카드 설명 */
.lab-description {
    font-family: 'Malgun Gothic', sans-serif;
    font-size: 14px;
    color: #a6c5c3;
    line-height: 1.8;
    min-height: 58px;
    margin-bottom: 15px;
}

/* 카테고리 */
.lab-category {
    font-family: 'Consolas', monospace;
    font-size: 11px;
    letter-spacing: 2px;
    color: #65d9c3;
    margin-bottom: 8px;
}

/* 페이지 이동 버튼 */
.stButton > button {
    background: #0c3538 !important;
    color: #9de9dc !important;
    border: 1px solid #32676a !important;
    border-radius: 7px !important;
    font-family: 'Consolas', monospace !important;
    font-weight: 600 !important;
    min-height: 45px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #65d9c3 !important;
    color: #061719 !important;
    border-color: #65d9c3 !important;
}

/* 하단 안내 */
.lab-footer {
    font-family: 'Consolas', monospace;
    color: #729b9b;
    font-size: 12px;
    text-align: center;
    line-height: 1.8;
    padding-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MAIN INTRODUCTION
# ==========================================

st.markdown("""
<div class="hero-title">
    Non-contact Particle Control
</div>

<div class="hero-description">
    자기영동과 정상파의 공통 원리를 기반으로
    세포 분리, 약물 무정형화 및 환경 미세입자의
    물리적 거동을 분석하는 연구 시뮬레이션 플랫폼입니다.
</div>
""", unsafe_allow_html=True)

st.divider()

st.markdown("""
<div class="section-label">
    RESEARCH MODULES / SELECT YOUR LAB
</div>
""", unsafe_allow_html=True)


# ==========================================
# LABORATORY DATA
# ==========================================

labs = [
    {
        "number": "01",
        "icon": "🧲",
        "title": "Magnetic",
        "category": "PHYSICS / MAGNETISM",
        "description": (
            "초상자성 자성유체와 음의 자기영동을 "
            "이용한 미세입자의 이동 특성 분석"
        ),
        "path": "pages/01_Magnetic_Field.py"
    },
    {
        "number": "02",
        "icon": "〰️",
        "title": "Acoustic",
        "category": "PHYSICS / WAVES",
        "description": (
            "정상파, 음파 부양 및 수중 음향영동의 "
            "물리적 원리 시뮬레이션"
        ),
        "path": "pages/02_Acoustic_Field.py"
    },
    {
        "number": "03",
        "icon": "🔬",
        "title": "Biology",
        "category": "BIOLOGY / CELL SCIENCE",
        "description": (
            "세포의 크기, 밀도 및 압축률에 따른 "
            "선택적 분리 조건 탐색"
        ),
        "path": "pages/03_Bio_Separation.py"
    },
    {
        "number": "04",
        "icon": "💊",
        "title": "Pharmacy",
        "category": "PHARMACY / MATERIALS",
        "description": (
            "음파 부양과 약물 무정형화, "
            "결정질 및 무정형 구조 비교"
        ),
        "path": "pages/04_Pharmaceutical.py"
    },
    {
        "number": "05",
        "icon": "🌿",
        "title": "Ecology",
        "category": "ECOLOGY / ENVIRONMENT",
        "description": (
            "가상 하천 시료의 미세조류와 "
            "미세플라스틱 분리 가능성 분석"
        ),
        "path": "pages/05_Eco_Separation.py"
    },
    {
        "number": "06",
        "icon": "📊",
        "title": "Research",
        "category": "DATA / ANALYSIS",
        "description": (
            "시뮬레이션 결과 비교, 연구 데이터 "
            "관리 및 CSV 내보내기"
        ),
        "path": "pages/06_Research_Dashboard.py"
    }
]


# ==========================================
# LABORATORY CARD FUNCTION
# ==========================================

def render_lab_card(lab):

    with st.container(border=True):

        st.markdown(
            f"""
            <div class="lab-icon">
                {lab['icon']}
            </div>

            <div class="lab-category">
                {lab['category']}
            </div>

            <div class="lab-title">
                {lab['number']} / {lab['title']}
            </div>

            <div class="lab-description">
                {lab['description']}
            </div>
            """,
            unsafe_allow_html=True
        )

        # 실제 페이지 이동 기능
        if st.button(
            "ENTER LAB →",
            key=f"enter_{lab['number']}",
            use_container_width=True
        ):
            st.switch_page(lab["path"])


# ==========================================
# LABORATORY GRID
# ==========================================

# 첫 번째 줄
row1 = st.columns(3, gap="medium")

for col, lab in zip(row1, labs[:3]):
    with col:
        render_lab_card(lab)

st.write("")

# 두 번째 줄
row2 = st.columns(3, gap="medium")

for col, lab in zip(row2, labs[3:]):
    with col:
        render_lab_card(lab)


# ==========================================
# RESEARCH INFORMATION
# ==========================================

st.divider()

st.markdown("""
<div class="section-label">
    RESEARCH INFORMATION
</div>
""", unsafe_allow_html=True)

with st.expander("ABOUT THIS PROJECT / 탐구 목적"):

    st.write(
        "자기영동과 음향영동의 공통 원리를 분석하고, "
        "입자의 물성 차이가 이동 방향과 속도에 "
        "미치는 영향을 탐구합니다."
    )

    st.write(
        "이를 세포의 선택적 분리, 약물의 물리화학적 "
        "특성 제어 및 생태·환경 미세입자 분석으로 "
        "확장합니다."
    )

with st.expander("MODEL LIMITATIONS / 모형의 한계"):

    st.write(
        "본 프로그램은 물리적 원리를 기반으로 한 "
        "이론적 시뮬레이션입니다."
    )

    st.write(
        "입자 프리셋은 수정 가능한 예시값이며, "
        "실제 시료 측정값이나 검증된 분리 성능을 "
        "의미하지 않습니다."
    )

    st.write(
        "브라운 운동, 열 효과, 입자 간 상호작용 등은 "
        "일부 계산 모형에서 단순화하거나 제외하였습니다."
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="lab-footer">
    BIOFIELD LAB / RESEARCH PLATFORM<br>
    PHYSICS · BIOLOGY · PHARMACY · ECOLOGY<br>
    THEORETICAL SIMULATION SYSTEM / V2.1
</div>
""", unsafe_allow_html=True)
