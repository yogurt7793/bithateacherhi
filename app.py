import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from core.theme import setup
from core.magnetic import magnetic
from core.acoustic import contrast, acoustic
from core.particles import PRESETS, particle_editor
from core.analysis import chart, line, motion, save as save_rows
setup()
page='Home'
def save(rows): return save_rows(rows,page)
st.title('Non-contact particle control')
st.write('자기영동과 정상파의 공통 원리를 세포 분리, 약물 무정형화 및 환경 미세입자 분석으로 확장하는 탐구 플랫폼입니다.')
for a,b in [('01 / Magnetic','초상자성 자성유체와 음의 자기영동'),('02 / Acoustic','정상파, 음파 부양과 수중 음향영동'),('03 / Biology','세포 물성에 따른 분리 조건 탐색'),('04 / Pharmacy','결정질과 무정형의 개념 비교'),('05 / Ecology','가상 하천 시료의 미세입자 분석'),('06 / Research','결과 저장 및 CSV 내보내기')]:
    st.subheader(a);st.write(b)
st.info('모든 입자 프리셋은 수정 가능한 예시값입니다. 실제 시료 측정값이나 검증된 분리 성능이 아닙니다.')
