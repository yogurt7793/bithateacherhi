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
page='Pharmacy'
def save(rows): return save_rows(rows,page)
st.header('04 / Pharmaceutical Lab');st.write('음파 부양은 용기 표면과의 접촉을 줄여 표면에 의한 불균일 핵생성 가능성을 낮출 수 있다. 무정형은 장거리 규칙성이 낮으며 일부 약물에서 용출 개선 가능성이 있지만 안정성 문제가 있다.')
a,b=st.columns(2);rng=np.random.default_rng(42);x,y=np.meshgrid(np.arange(8),np.arange(8))
for col,title,xx,yy in [(a,'Crystalline',x.ravel(),y.ravel()),(b,'Amorphous',rng.uniform(0,7,64),rng.uniform(0,7,64))]:
    with col:
        st.subheader(title);fig=go.Figure(go.Scatter(x=xx,y=yy,mode='markers',marker=dict(size=10,color='#65d9c3')));fig.update_layout(xaxis=dict(visible=False,range=[-1,8]),yaxis=dict(visible=False,range=[-1,8],scaleanchor='x'));chart(fig)
contact=st.radio('Environment',['Container contact','Containerless levitation']);st.info('용기 표면이 핵생성 경로를 제공할 수 있습니다.' if contact=='Container contact' else '용기 표면에 의한 핵생성 경로를 줄일 수 있으나 결정화를 완전히 방지하지는 않습니다.');st.caption('구조 그림은 개념 모형입니다. 실제 분자 구조, 결정화 속도 또는 용해도를 예측하지 않습니다.')
