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
page='Magnetic'
def save(rows): return save_rows(rows,page)
st.header('01 / Magnetic Field Lab')
with st.expander("EXPERIMENT GUIDE / 실험 활동 안내", expanded=True):
    st.markdown('**탐구 목표**  \n자기감수율과 입자 크기가 이동 방향 및 종단속도에 미치는 영향을 확인한다.')
    st.markdown('**핵심 원리**  \n자성유체의 나노입자는 초상자성을 나타낼 수 있다. 입자와 매질의 자기감수율 차이 Δχ가 음수이면 약한 자기장 쪽으로 이동한다. 자기력과 점성 항력이 균형을 이루면 종단속도에 도달한다.')
    st.markdown('**변수 및 조작 방법**  \nRadius: 입자 반지름(µm) / Δχ: 입자−매질 자기감수율 차이 / Gradient of B²: 자기장 제곱의 공간 기울기 / Viscosity: 매질 점성계수')
    st.markdown('**추천 탐구 활동**  \n반지름 5→10 µm, Δχ −0.001, 기울기 1, 점성 0.001을 유지한다. 다음으로 Δχ의 부호를 바꾸고 마지막으로 기울기를 0으로 설정한다. 각 조건에서 결과를 저장한다.')
    st.markdown('**결과 해석**  \n반지름을 두 배로 하면 속력이 네 배가 되는지, Δχ 부호에 따라 방향이 바뀌는지 확인한다. Play는 계산된 위치의 시각화이며 실제 재생 시간과 물리 시간이 같지는 않다.')
    st.markdown('**모형의 한계**  \n구형 입자, 일정한 기울기, 낮은 레이놀즈수 및 선형 자기응답을 가정한다. 실제 세포 분리 효율은 예측하지 않는다.')
st.write('자성유체의 초상자성은 외부 자기장에 대한 반응과 관련된다. 음의 자기영동은 입자와 매질의 자기감수율 차이가 음수일 때 약한 자기장 방향으로 이동하는 현상이다.')
a,b=st.columns([1,2]);r=a.slider('Radius (µm)',1.,20.,5.);chi=a.slider('Δχ',-.002,.002,-.001,.0001,format='%.4f');g=a.slider('Gradient of B² (T²/m)',0.,5.,1.);eta=a.number_input('Viscosity (Pa·s)',.0001,.1,.001,format='%.5f');v=float(magnetic(r,chi,g,eta));b.metric('Terminal velocity (µm/s)',f'{v:.3f}');b.write('약한 자기장 방향' if v<0 else '강한 자기장 방향' if v>0 else '이동 없음')
t=np.linspace(0,5,61);motion(['Particle'],[v*t],t,[-max(10,abs(v)*6),max(10,abs(v)*6)])
x=np.linspace(.1,20,100);line(x,abs(magnetic(x,chi,g,eta)),'Radius (µm)','Speed (µm/s)');st.latex(r'v\propto r^2\Delta\chi');save([dict(module='Magnetic',particle='Custom',radius=r,chi=chi,gradient=g,eta=eta,velocity=v)])

st.subheader('Research insight / 탐구 결과')
v2=float(magnetic(2*r,chi,g,eta))
st.write(f'현재 종단속도는 {v:.3f} µm/s이며, 반지름만 두 배로 바꾸면 {v2:.3f} µm/s입니다.')
st.write('속력이 4배가 됩니다.' if v else '자기감수율 차이 또는 기울기가 0이므로 자기영동 속도는 0입니다.')
st.caption('반지름 두 배 조건은 동일한 선형 응답과 스토크스 항력을 가정한 이론적 비교입니다.')
