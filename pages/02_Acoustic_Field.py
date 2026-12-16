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
st.header('02 / Acoustic Field Lab');medium=st.radio('Medium',['Air','Water'],horizontal=True);c=343 if medium=='Air' else 1480
f=st.slider('Frequency (kHz)',20,100,40) if medium=='Air' else st.slider('Frequency (kHz)',100,3000,2000,100)
d=c/(2*f*1000);st.metric('Node spacing (mm)',f'{d*1000:.3f}');x=np.linspace(0,4*d,600);fig=go.Figure(go.Scatter(x=x*1000,y=np.cos(np.pi*x/d),line=dict(color='#65d9c3')))
for n in np.arange(.5,4,.999999):fig.add_vline(x=n*d*1000,line_dash='dot',line_color='#e8b56b')
fig.update_layout(xaxis_title='Position (mm)',yaxis_title='Normalized pressure');chart(fig)
if medium=='Air':
    st.write('공기 중 부양: 음향 복사력과 중력이 균형을 이루고 총 퍼텐셜이 극소인 위치에서 안정화된다. 아래는 마디 주변의 개념적 부양 위치이며 실제 평형 위치는 아니다.')
    fig=go.Figure(go.Scatter(x=[0]*4,y=(np.arange(4)+.5)*d*1000,mode='markers',marker=dict(size=18,color='#e8b56b')));fig.update_layout(yaxis_title='Height (mm)',xaxis=dict(visible=False,range=[-1,1]));chart(fig)
else:
    r=st.slider('Particle radius (µm)',1.,15.,5.);phi=st.slider('Acoustic contrast factor',-.3,.3,.1,.01);E=st.slider('Energy density (J/m³)',0.,30.,10.);v=float(acoustic(r,phi,f*1000,E,.001));st.metric('Peak signed velocity (µm/s)',f'{v:.2f}');st.write('양의 대조인자는 음압 마디, 음의 대조인자는 음압 배로 이동한다.')
save([dict(module='Acoustic',medium=medium,frequency_kHz=f,node_spacing_mm=d*1000)])
