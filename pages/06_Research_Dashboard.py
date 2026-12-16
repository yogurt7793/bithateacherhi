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
page='Dashboard'
def save(rows): return save_rows(rows,page)
st.header('06 / Research Dashboard');df=pd.DataFrame(st.session_state.runs)
if df.empty:st.info('각 실험실에서 결과 저장 버튼을 눌러 주세요.')
else:
    st.metric('Saved records',len(df));st.dataframe(df,use_container_width=True);st.download_button('CSV 다운로드',df.to_csv(index=False).encode('utf-8-sig'),'biofield_results.csv','text/csv')
    if 'velocity' in df:
        d=df.dropna(subset=['velocity']);fig=go.Figure(go.Scatter(x=d['radius'],y=d['velocity'],mode='markers',text=d['module'],marker=dict(size=10,color='#65d9c3')));fig.update_layout(xaxis_title='Radius (µm)',yaxis_title='Signed velocity (µm/s)');chart(fig)
    if st.button('저장 결과 초기화'):st.session_state.runs=[];st.rerun()
st.subheader('Model limitations');st.write('구형 입자, 낮은 레이놀즈수, 선형 자기응답, 단순 정상파를 가정합니다. 브라운 운동, 음향 유동, 세포 운동, 입자 간 상호작용은 제외합니다. 저장은 현재 세션에 한정됩니다.')
st.subheader('References');st.markdown('[Pamme (2006), Magnetism and microfluidics](https://doi.org/10.1039/B513005K)\n\n[Bruus (2012), Acoustic radiation force on small particles](https://doi.org/10.1039/C2LC21068A)\n\n[Settnes & Bruus (2012), Forces acting on a small particle in an acoustical field](https://doi.org/10.1103/PhysRevE.85.016327)');st.caption('참고문헌은 모형 검토용이며 프리셋 수치의 출처로 사용하지 않았습니다.')
