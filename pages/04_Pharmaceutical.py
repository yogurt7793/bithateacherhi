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
st.header('04 / Pharmaceutical Lab')
with st.expander("EXPERIMENT GUIDE / 실험 활동 안내", expanded=True):
    st.markdown('**탐구 목표**  \n음파 부양이 약물의 결정화 환경에 미치는 영향과 무정형 구조의 장단점을 이해한다.')
    st.markdown('**핵심 원리**  \n결정질은 장거리 규칙성이 있고 무정형은 장거리 규칙성이 부족하다. 용기 표면은 불균일 핵생성 경로를 제공할 수 있다. 비접촉 부양은 그 경로를 줄일 수 있으나 결정화를 반드시 막지는 않는다.')
    st.markdown('**변수 및 조작 방법**  \nEnvironment: 용기 접촉 또는 비접촉 부양 환경 선택 / Crystalline·Amorphous: 구조 비교 그림')
    st.markdown('**추천 탐구 활동**  \n두 구조의 배열을 비교한다. Container contact와 Containerless levitation을 번갈아 선택하여 핵생성 경로의 차이를 설명한다. 무정형 약물의 용출 개선 가능성과 재결정화 위험을 함께 정리한다.')
    st.markdown('**결과 해석**  \n무정형은 일부 약물에서 용출 또는 겉보기 용해도 개선에 유리할 수 있지만 안정성이 낮아질 수 있다. 부양 자체가 무정형화를 보장하지 않는다.')
    st.markdown('**모형의 한계**  \n그림은 개념 모형이며 분자 동역학, 핵생성 속도, 실제 용해도 계산은 수행하지 않는다. 이 페이지에는 수치 결과 저장 기능이 없다.')
st.write('음파 부양은 용기 표면과의 접촉을 줄여 표면에 의한 불균일 핵생성 가능성을 낮출 수 있다. 무정형은 장거리 규칙성이 낮으며 일부 약물에서 용출 개선 가능성이 있지만 안정성 문제가 있다.')
a,b=st.columns(2);rng=np.random.default_rng(42);x,y=np.meshgrid(np.arange(8),np.arange(8))
for col,title,xx,yy in [(a,'Crystalline',x.ravel(),y.ravel()),(b,'Amorphous',rng.uniform(0,7,64),rng.uniform(0,7,64))]:
    with col:
        st.subheader(title);fig=go.Figure(go.Scatter(x=xx,y=yy,mode='markers',marker=dict(size=10,color='#65d9c3')));fig.update_layout(xaxis=dict(visible=False,range=[-1,8]),yaxis=dict(visible=False,range=[-1,8],scaleanchor='x'));chart(fig)
contact=st.radio('Environment',['Container contact','Containerless levitation']);st.info('용기 표면이 핵생성 경로를 제공할 수 있습니다.' if contact=='Container contact' else '용기 표면에 의한 핵생성 경로를 줄일 수 있으나 결정화를 완전히 방지하지는 않습니다.');st.caption('구조 그림은 개념 모형입니다. 실제 분자 구조, 결정화 속도 또는 용해도를 예측하지 않습니다.')

st.subheader('Research insight / 핵생성 경로 비교')
steps=['용기 표면 접촉','표면에 의한 불균일 핵생성 경로 존재','결정 성장 가능'] if contact=='Container contact' else ['음파 부양으로 용기 접촉 제거','용기 표면 핵생성 경로 감소 가능','무정형 형성에 유리할 수 있음']
fig=go.Figure()
for i,label in enumerate(steps):
    fig.add_annotation(x=.5,y=2-i,text=label,showarrow=False,bgcolor='#123c40',bordercolor='#65d9c3',borderpad=8,font=dict(size=14))
    if i<2: fig.add_annotation(x=.5,y=1.5-i,text='↓',showarrow=False,font=dict(size=24,color='#65d9c3'))
fig.update_layout(xaxis=dict(visible=False,range=[0,1]),yaxis=dict(visible=False,range=[-.5,2.5]));chart(fig)
st.write('무정형 약물은 일부 조건에서 용출 및 겉보기 용해도 개선에 유리하지만 재결정화 위험이 있습니다. 온도, 냉각 속도, 조성도 중요합니다.')
st.caption('개념적 인과관계이며 핵생성 확률이나 실제 약물 성능을 계산하지 않습니다.')
