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
page='Bio'
def save(rows): return save_rows(rows,page)
eco=False;
st.header('05 / Eco Separation Lab' if eco else '03 / Bio Separation Lab')
with st.expander("EXPERIMENT GUIDE / 실험 활동 안내", expanded=True):
    st.markdown('**탐구 목표**  \n세포의 크기·밀도·압축률 차이가 비접촉 분리 가능성에 미치는 영향을 비교한다.')
    st.markdown('**핵심 원리**  \n음향영동은 세포와 매질의 밀도·압축률 차이에 의존한다. 자기영동은 자기감수율 차이를 이용하며 자성유체 등의 매질이 필요하다. 세포의 생리적 상태에 따른 물성 변화도 이동에 영향을 줄 수 있다.')
    st.markdown('**변수 및 조작 방법**  \nParticles: 비교 대상 / Method: 음향 또는 자기영동 / Duration: 모형 시간 / 각 입자 펼침 메뉴: 반지름·밀도·압축률·Δχ / Medium density 및 compressibility: 매질 물성')
    st.markdown('**추천 탐구 활동**  \n적혈구와 백혈구를 선택하고 기본 조건에서 Play를 누른다. 두 입자의 반지름을 같게 설정하여 물성 차이만 비교한 뒤 반지름을 바꿔 크기 효과를 확인한다. 자기영동으로 전환하여 비교하고 저장한다.')
    st.markdown('**결과 해석**  \nPeak speed 그래프는 최대 속력 비교이며 표의 displacement는 설정 시간 동안의 이동 거리(부호 포함)이다. 같은 마디로 이동하더라도 도달 속도가 다를 수 있다.')
    st.markdown('**모형의 한계**  \n프리셋은 예시값이다. 적혈구는 비구형이며 실제 혈액 세포는 등장성 매질과 생존성 검증이 필요하다. 분리율은 계산하지 않는다.')
st.write('가상 하천 시료의 미세조류와 미세플라스틱 비교' if eco else '세포의 크기와 물성에 따른 선택적 분리 가능성 탐색')
st.caption('프리셋은 검증 전 예시값이며 세포는 등가 구형으로 근사합니다. 실제 세포에는 적절한 등장성 매질이 필요합니다.')
st.markdown('**물성의 생물학적 의미:** 적혈구는 산소 운반에 특화된 비구형 세포이며 백혈구는 면역 기능을 담당하는 다양한 세포군입니다. 미세조류의 지질 등 내부 구성은 밀도와 압축률에 영향을 줄 수 있습니다.' if not eco else '**환경 응용:** 미세조류는 일차 생산자이며 폴리스티렌은 미세플라스틱의 한 예입니다. 실제 하천 시료가 아닌 가상 비교입니다.')
names=st.multiselect('Particles',list(PRESETS),default=['Microalgae','Polystyrene'] if eco else ['Red blood cell','White blood cell','Microalgae'])
method=st.radio('Method',['Acoustic','Magnetic'],horizontal=True);eta=st.number_input('Viscosity (Pa·s)',.0001,.1,.001,format='%.5f');duration=st.slider('Duration (s)',1.,20.,5.);t=np.linspace(0,duration,81);rows=[];paths=[]
if method=='Acoustic':
    f=st.slider('Frequency (MHz)',.2,3.,2.);E=st.slider('Energy density (J/m³)',0.,30.,10.);rm=st.number_input('Medium density',800.,1500.,1000.);km=st.number_input('Medium compressibility (TPa⁻¹)',200.,700.,450.);k=2*np.pi*f*1e6/1480;span=1480/(2*f*1e6)*1e6
else:g=st.slider('Gradient of B² (T²/m)',0.,5.,1.);span=1000.;st.caption('자성유체 등 자기감수율 차이를 제공하는 매질을 가정합니다.')
for i,n in enumerate(names):
    with st.expander(n,expanded=True):r,rho,kap,chi=particle_editor(n,str(i)+n+page)
    if method=='Acoustic':
        phi=contrast(rho,kap,rm,km);v=float(acoustic(r,phi,f*1e6,E,eta));p=span/np.pi*np.arctan(np.exp(np.clip(2*k*1e-6*v*t,-700,700)))  # exact solution, initial x=span/4
        row=dict(phi=phi,frequency_MHz=f,energy=E,medium_density=rm,medium_compressibility=km)
    else:
        v=float(magnetic(r,chi,g,eta));p=np.clip(span*.5+v*t,0,span);row=dict(chi=chi,gradient=g)
    paths.append(p);rows.append(dict(module='Eco' if eco else 'Bio',method=method,particle=n,radius=r,density=rho,compressibility=kap,eta=eta,duration=duration,velocity=v,displacement=float(p[-1]-p[0]),**row))
if rows:
    motion(names,paths,t,[0,span]);df=pd.DataFrame(rows);st.dataframe(df,use_container_width=True);fig=go.Figure(go.Bar(x=names,y=[abs(r['velocity']) for r in rows],marker_color='#65d9c3'));fig.update_layout(yaxis_title='Peak speed (µm/s)');chart(fig);save(rows)
    st.caption('속도 차이는 분리 가능성의 지표일 뿐입니다. 같은 포획 위치에 도달할 수 있으며 실제 분리율은 계산하지 않습니다.')

if rows:
    st.subheader('Research insight / 탐구 결과')
    for row in rows:
        st.write(f"{row['particle']}: 속력 계수 {abs(row['velocity']):.2f} µm/s, 위치 변화 {row['displacement']:.2f} µm")
    if len(rows)>1:
        ends=[float(p[-1]) for p in paths]
        st.write(f'관찰 종료 시 입자 위치의 최대 차이는 {max(ends)-min(ends):.2f} µm입니다.')
        st.write('같은 포획 위치로 이동하는 입자는 일시적 속도 차이가 있어도 최종 분리가 보장되지 않습니다. 분리율을 판단하려면 유동과 포획 장치의 추가 검증이 필요합니다.')
