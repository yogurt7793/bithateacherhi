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
st.header('06 / Research Dashboard')
with st.expander("EXPERIMENT GUIDE / 실험 활동 안내", expanded=True):
    st.markdown('**탐구 목표**  \n저장한 실험 조건과 결과를 비교하여 탐구 결론을 작성한다.')
    st.markdown('**핵심 원리**  \n한 번에 하나의 독립변수만 바꾸고 나머지는 통제해야 변수의 영향을 해석할 수 있다.')
    st.markdown('**변수 및 조작 방법**  \nSaved records: 저장된 행 수 / velocity: 자기영동 종단속도 또는 음향영동 최대 속도 계수 / displacement: 위치 변화 / CSV 다운로드: 결과 내보내기')
    st.markdown('**추천 탐구 활동**  \n각 실험실에서 조건별 결과를 저장한 뒤 이 페이지를 연다. 같은 방법과 매질 조건의 행끼리 비교한다. CSV를 다운로드하여 보고서 그래프와 결론에 활용한다.')
    st.markdown('**결과 해석**  \n반지름과 속도 산점도에서 같은 실험 조건끼리 비교한다. 자기영동과 음향영동의 속도 정의가 다르므로 혼합 그래프만으로 우열을 판단하지 않는다.')
    st.markdown('**모형의 한계**  \n현재 접속 세션에만 저장된다. 약학 페이지는 개념 비교이므로 저장 대상이 아니다. 초기화 전에 CSV를 다운로드한다.')
df=pd.DataFrame(st.session_state.runs)
if df.empty:
    st.info('각 실험실에서 결과 저장 버튼을 눌러 주세요.')
else:
    st.metric('Saved records',len(df))
    module=st.selectbox('실험실 선택',sorted(df.module.unique()))
    d=df[df.module==module].copy()
    if 'method' in d:
        d['method']=d['method'].fillna(module)
        method=st.selectbox('실험 방법',sorted(d.method.unique()))
        d=d[d.method==method]
    if 'medium' in d and d.medium.notna().any():
        medium=st.selectbox('매질',sorted(d.medium.dropna().unique()));d=d[d.medium==medium]
    st.dataframe(d,use_container_width=True)
    st.download_button('전체 CSV 다운로드',df.to_csv(index=False).encode('utf-8-sig'),'biofield_results.csv','text/csv')
    if 'velocity' in d and 'radius' in d:
        d=d.dropna(subset=['velocity','radius'])
        for col in ['eta','gradient','chi','frequency_MHz','energy','medium_density','medium_compressibility','phi']:
            if col in d and d[col].notna().any():
                vals=sorted(d[col].dropna().unique())
                val=st.selectbox(col,vals,key='filter_'+col)
                d=d[d[col]==val]
        if not d.empty:
            fig=go.Figure(go.Scatter(x=d.radius,y=d.velocity.abs(),mode='markers',text=d.particle if 'particle' in d else None));fig.update_layout(xaxis_title='Radius (µm)',yaxis_title='Speed magnitude (µm/s)');chart(fig)
            st.caption('동일한 필터 조건에서 반지름과 속력을 비교합니다. 음향영동은 최대 속도 계수, 자기영동은 종단속도입니다.')
    if st.button('저장 결과 초기화'):st.session_state.runs=[];st.rerun()
st.subheader('Model limitations');st.write('구형 입자와 단순 물리장을 가정합니다. 실제 분리율 및 약물 성능은 검증하지 않았습니다. 저장은 현재 세션에 한정됩니다.')
st.subheader('References')
st.markdown('[Pamme (2006), Magnetism and microfluidics](https://doi.org/10.1039/B513005K)')
st.markdown('[Bruus (2012), Acoustic radiation force on small particles](https://doi.org/10.1039/C2LC21068A)')
st.markdown('[Settnes & Bruus (2012)](https://doi.org/10.1103/PhysRevE.85.016327)')
st.markdown('[약물 음파 부양 관련 문헌 검색](https://scholar.google.com/scholar?q=acoustic+levitation+pharmaceutical+amorphization)')
st.caption('물성 프리셋은 문헌 검증 전 예시값입니다. 약학 문헌 링크는 검색용이며 검증된 인용 목록이 아닙니다.')
