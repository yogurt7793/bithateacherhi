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
page='Acoustic'
def save(rows): return save_rows(rows,page)
st.header('02 / Acoustic Field Lab')
with st.expander("EXPERIMENT GUIDE / 실험 활동 안내", expanded=True):
    st.markdown('**탐구 목표**  \n정상파의 진동수와 매질에 따른 마디 간격을 비교하고 공기 중 부양과 수중 음향영동을 구분한다.')
    st.markdown('**핵심 원리**  \n정상파의 이웃한 음압 마디 간격은 d=c/(2f)이다. 공기 중 부양은 중력과 음향력이 균형을 이루는 안정 위치에서 발생한다. 수중에서는 음향 대조인자에 따라 마디 또는 배로 이동한다.')
    st.markdown('**변수 및 조작 방법**  \nMedium: 공기/물 / Frequency: 진동수(kHz) / Particle radius: 반지름 / Acoustic contrast factor: 음향 대조인자 / Energy density: 음향 에너지 밀도')
    st.markdown('**추천 탐구 활동**  \n공기에서 20→40 kHz, 물에서 1000→2000 kHz로 바꾸고 마디 간격을 기록한다. 물에서 대조인자 +0.1과 −0.1, 에너지 밀도 0과 10을 비교한다.')
    st.markdown('**결과 해석**  \n진동수가 두 배이면 마디 간격은 절반이다. 공기 40 kHz에서 약 4.29 mm, 물 2000 kHz에서 0.37 mm를 확인한다. 수중 표시 속도는 위치에 따른 최대 속도의 부호 있는 계수이며 실제 순간속도는 위치에 따라 다르다.')
    st.markdown('**모형의 한계**  \n공기 부양 그림은 개념적 마디 위치이며 중력을 포함한 평형 계산은 아니다. 물의 음속은 1480 m/s로 고정한다.')
medium=st.radio('Medium',['Air','Water'],horizontal=True);c=343 if medium=='Air' else 1480
f=st.slider('Frequency (kHz)',20,100,40) if medium=='Air' else st.slider('Frequency (kHz)',100,3000,2000,100)
d=c/(2*f*1000);st.metric('Node spacing (mm)',f'{d*1000:.3f}');x=np.linspace(0,4*d,600);fig=go.Figure(go.Scatter(x=x*1000,y=np.cos(np.pi*x/d),line=dict(color='#65d9c3')))
for n in np.arange(.5,4,.999999):fig.add_vline(x=n*d*1000,line_dash='dot',line_color='#e8b56b')
fig.update_layout(xaxis_title='Position (mm)',yaxis_title='Normalized pressure');chart(fig)
if medium=='Air':
    st.write('공기 중 부양: 음향 복사력과 중력이 균형을 이루고 총 퍼텐셜이 극소인 위치에서 안정화된다. 아래는 마디 주변의 개념적 부양 위치이며 실제 평형 위치는 아니다.')
    fig=go.Figure(go.Scatter(x=[0]*4,y=(np.arange(4)+.5)*d*1000,mode='markers',marker=dict(size=18,color='#e8b56b')));fig.update_layout(yaxis_title='Height (mm)',xaxis=dict(visible=False,range=[-1,1]));chart(fig)
else:
    r=st.slider('Particle radius (µm)',1.,15.,5.);phi=st.slider('Acoustic contrast factor',-.3,.3,.1,.01);E=st.slider('Energy density (J/m³)',0.,30.,10.);v=float(acoustic(r,phi,f*1000,E,.001));st.metric('Peak signed velocity (µm/s)',f'{v:.2f}');st.write('양의 대조인자는 음압 마디, 음의 대조인자는 음압 배로 이동한다.')
    st.write('현재 조건에서 ' + ('음압 마디 방향으로 이동합니다.' if v>0 else '음압 배 방향으로 이동합니다.' if v<0 else '음향 복사력에 의한 이동이 없습니다.'))
    st.caption('표시값은 부호 있는 최대 속도 계수이며 순간속도는 위치에 따라 달라집니다.')
if medium=='Air':
    st.markdown('**부양 평형 개념:** ↑ 음향 복사력 / ↓ 중력. 두 힘이 균형을 이루고 총 퍼텐셜이 극소인 위치에서 안정화됩니다. 실제 평형 높이는 계산하지 않습니다.')
row=dict(module='Acoustic',medium=medium,frequency_MHz=f/1000,node_spacing_mm=d*1000)
if medium=='Water':
    row.update(method='Acoustic',particle='Custom',radius=r,phi=phi,energy=E,eta=.001,velocity=v)
st.subheader('Research insight / 탐구 결과')
st.write(f'현재 마디 간격은 {d*1000:.3f} mm이며, 같은 매질에서 진동수를 두 배로 하면 {d*500:.3f} mm가 됩니다.')
save([row])
