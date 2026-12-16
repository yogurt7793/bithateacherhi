import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title='BioField Lab',page_icon='⚛️',layout='wide')
st.markdown('''<style>
.stApp {background:#061719;color:#d8e9e8} [data-testid="stSidebar"] {background:#092326} h1,h2,h3 {font-family: 'Consolas','Courier New','Malgun Gothic',monospace;letter-spacing:0.02em;color:#9de9dc!important} [data-testid="stMetricValue"] {font-family:Consolas,monospace;color:#63d8c3} .brand {font-family:Consolas,monospace;font-size:36px;font-weight:700;color:#91e3d5;letter-spacing:2px} .sub {color:#8baeb0;letter-spacing:2px;font-size:12px} </style>''',unsafe_allow_html=True)
st.markdown('<div class="brand">⚛ BIOFIELD LAB</div><div class="sub">PHYSICS / BIOLOGY / PHARMACY / ECOLOGY</div>',unsafe_allow_html=True)
PAGES=['00 · Home','01 · Magnetic Field','02 · Acoustic Field','03 · Bio Separation','04 · Pharmaceutical','05 · Eco Separation','06 · Research Dashboard']
page=st.sidebar.radio('RESEARCH MODULES',PAGES)
st.sidebar.caption('MODEL LAB / v1.0 · 이론 시뮬레이션')
if 'runs' not in st.session_state: st.session_state.runs=[]
MU=4*np.pi*1e-7
# Illustrative presets, not validated measurements.
PRESETS={'Red blood cell':(3,1092,348,-1e-4),'White blood cell':(6,1060,380,-1e-4),'Microalgae':(5.6,1030,410,-1e-4),'Polystyrene':(5,1050,249,-1e-4)}
def magnetic(r,chi,g,eta): return chi*(np.asarray(r)*1e-6)**2*g/(9*MU*eta)*1e6
def contrast(rho,kappa,rm=1000,km=450): return (1-kappa/km)/3+(rho-rm)/(2*rho+rm)
def acoustic(r,phi,f,E,eta,c=1480): return 2*(np.asarray(r)*1e-6)**2*(2*np.pi*f/c)*E*phi/(3*eta)*1e6
def chart(fig):
    fig.update_layout(template='plotly_dark',paper_bgcolor='#092326',plot_bgcolor='#092326',font=dict(family='Consolas, monospace',color='#d8e9e8'),margin=dict(l=45,r=20,t=35,b=45),height=350)
    st.plotly_chart(fig,use_container_width=True)
def line(x,y,xlabel,ylabel,name='Model'):
    fig=go.Figure(go.Scatter(x=x,y=y,name=name,line=dict(color='#65d9c3',width=3)));fig.update_layout(xaxis_title=xlabel,yaxis_title=ylabel);chart(fig)
def save(rows):
    if st.button('실험 결과 저장',key='save_'+page):
        st.session_state.runs.extend(rows);st.success('현재 세션에 저장했습니다.')
def motion(names,paths,t,span):
    fig=go.Figure()
    colors=['#65d9c3','#e8b56b','#b9a0f2','#76a9ef']
    for i,(n,p) in enumerate(zip(names,paths)):
        fig.add_trace(go.Scatter(x=[p[0]],y=[i],mode='markers',name=n,marker=dict(size=15,color=colors[i%4])))
    frames=[go.Frame(data=[go.Scatter(x=[p[j]],y=[i]) for i,p in enumerate(paths)],name=str(j)) for j in range(len(t))]
    fig.frames=frames
    fig.update_layout(xaxis=dict(title='Position (µm)',range=span),yaxis=dict(tickvals=list(range(len(names))),ticktext=names,range=[-.6,len(names)-.4]),updatemenus=[dict(type='buttons',buttons=[dict(label='▶ Play',method='animate',args=[None,dict(frame=dict(duration=55,redraw=True),fromcurrent=True)]),dict(label='Pause',method='animate',args=[[None],dict(mode='immediate',frame=dict(duration=0))])])],sliders=[dict(steps=[dict(label=f'{t[j]:.1f}s',method='animate',args=[[str(j)],dict(mode='immediate',frame=dict(duration=0,redraw=True))]) for j in range(0,len(t),5)])]);chart(fig)
def particle_editor(name,key):
    r,rho,k,chi=PRESETS[name]
    a,b,c,d=st.columns(4)
    return (a.number_input('Radius (µm)',.1,50.,float(r),key=key+'r'),b.number_input('Density (kg/m³)',500.,2000.,float(rho),key=key+'rho'),c.number_input('Compressibility (TPa⁻¹)',100.,900.,float(k),key=key+'k'),d.number_input('Δχ',-.01,.01,float(chi),format='%.6f',key=key+'chi'))
if page==PAGES[0]:
    st.title('Non-contact particle control')
    st.write('자기영동과 정상파의 공통 원리를 세포 분리, 약물 무정형화 및 환경 미세입자 분석으로 확장하는 탐구 플랫폼입니다.')
    for a,b in [('01 / Magnetic','초상자성 자성유체와 음의 자기영동'),('02 / Acoustic','정상파, 음파 부양과 수중 음향영동'),('03 / Biology','세포 물성에 따른 분리 조건 탐색'),('04 / Pharmacy','결정질과 무정형의 개념 비교'),('05 / Ecology','가상 하천 시료의 미세입자 분석'),('06 / Research','결과 저장 및 CSV 내보내기')]:
        st.subheader(a);st.write(b)
    st.info('모든 입자 프리셋은 수정 가능한 예시값입니다. 실제 시료 측정값이나 검증된 분리 성능이 아닙니다.')
elif page==PAGES[1]:
    st.header('01 / Magnetic Field Lab')
    st.write('자성유체의 초상자성은 외부 자기장에 대한 반응과 관련된다. 음의 자기영동은 입자와 매질의 자기감수율 차이가 음수일 때 약한 자기장 방향으로 이동하는 현상이다.')
    a,b=st.columns([1,2]);r=a.slider('Radius (µm)',1.,20.,5.);chi=a.slider('Δχ',-.002,.002,-.001,.0001,format='%.4f');g=a.slider('Gradient of B² (T²/m)',0.,5.,1.);eta=a.number_input('Viscosity (Pa·s)',.0001,.1,.001,format='%.5f');v=float(magnetic(r,chi,g,eta));b.metric('Terminal velocity (µm/s)',f'{v:.3f}');b.write('약한 자기장 방향' if v<0 else '강한 자기장 방향' if v>0 else '이동 없음')
    t=np.linspace(0,5,61);motion(['Particle'],[v*t],t,[-max(10,abs(v)*6),max(10,abs(v)*6)])
    x=np.linspace(.1,20,100);line(x,abs(magnetic(x,chi,g,eta)),'Radius (µm)','Speed (µm/s)');st.latex(r'v\propto r^2\Delta\chi');save([dict(module='Magnetic',particle='Custom',radius=r,chi=chi,gradient=g,eta=eta,velocity=v)])
elif page==PAGES[2]:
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
elif page in [PAGES[3],PAGES[5]]:
    eco=page==PAGES[5];st.header('05 / Eco Separation Lab' if eco else '03 / Bio Separation Lab')
    st.write('가상 하천 시료의 미세조류와 미세플라스틱 비교' if eco else '세포의 크기와 물성에 따른 선택적 분리 가능성 탐색')
    st.caption('프리셋은 검증 전 예시값이며 세포는 등가 구형으로 근사합니다. 실제 세포에는 적절한 등장성 매질이 필요합니다.')
    names=st.multiselect('Particles',list(PRESETS),default=['Microalgae','Polystyrene'] if eco else ['Red blood cell','White blood cell','Microalgae'])
    method=st.radio('Method',['Acoustic','Magnetic'],horizontal=True);eta=st.number_input('Viscosity (Pa·s)',.0001,.1,.001,format='%.5f');duration=st.slider('Duration (s)',1.,20.,5.);t=np.linspace(0,duration,81);rows=[];paths=[]
    if method=='Acoustic':
        f=st.slider('Frequency (MHz)',.2,3.,2.);E=st.slider('Energy density (J/m³)',0.,30.,10.);rm=st.number_input('Medium density',800.,1500.,1000.);km=st.number_input('Medium compressibility (TPa⁻¹)',200.,700.,450.);k=2*np.pi*f*1e6/1480;span=1480/(2*f*1e6)*1e6
    else:g=st.slider('Gradient of B² (T²/m)',0.,5.,1.);span=1000.;st.caption('자성유체 등 자기감수율 차이를 제공하는 매질을 가정합니다.')
    for i,n in enumerate(names):
        with st.expander(n,expanded=True):r,rho,kap,chi=particle_editor(n,str(i)+n+page)
        if method=='Acoustic':
            phi=contrast(rho,kap,rm,km);v=float(acoustic(r,phi,f*1e6,E,eta));p=[span*.25]
            # dx/dt = v sin(2kx); pressure node at span/2.
            for dt in np.diff(t):
                # substep for stability near node
                steps=max(1,int(abs(v)*dt/max(span*.02,1e-9))+1);x=p[-1]
                for _ in range(steps):x+=v*np.sin(2*k*x*1e-6)*dt/steps
                p.append(x)
            row=dict(phi=phi,frequency_MHz=f,energy=E,medium_density=rm,medium_compressibility=km)
        else:
            v=float(magnetic(r,chi,g,eta));p=np.clip(span*.5+v*t,0,span);row=dict(chi=chi,gradient=g)
        paths.append(p);rows.append(dict(module='Eco' if eco else 'Bio',method=method,particle=n,radius=r,density=rho,compressibility=kap,eta=eta,duration=duration,velocity=v,displacement=float(p[-1]-p[0]),**row))
    if rows:
        motion(names,paths,t,[0,span]);df=pd.DataFrame(rows);st.dataframe(df,use_container_width=True);fig=go.Figure(go.Bar(x=names,y=[abs(r['velocity']) for r in rows],marker_color='#65d9c3'));fig.update_layout(yaxis_title='Peak speed (µm/s)');chart(fig);save(rows)
        st.caption('속도 차이는 분리 가능성의 지표일 뿐입니다. 같은 포획 위치에 도달할 수 있으며 실제 분리율은 계산하지 않습니다.')
elif page==PAGES[4]:
    st.header('04 / Pharmaceutical Lab');st.write('음파 부양은 용기 표면과의 접촉을 줄여 표면에 의한 불균일 핵생성 가능성을 낮출 수 있다. 무정형은 장거리 규칙성이 낮으며 일부 약물에서 용출 개선 가능성이 있지만 안정성 문제가 있다.')
    a,b=st.columns(2);rng=np.random.default_rng(42);x,y=np.meshgrid(np.arange(8),np.arange(8))
    for col,title,xx,yy in [(a,'Crystalline',x.ravel(),y.ravel()),(b,'Amorphous',rng.uniform(0,7,64),rng.uniform(0,7,64))]:
        with col:
            st.subheader(title);fig=go.Figure(go.Scatter(x=xx,y=yy,mode='markers',marker=dict(size=10,color='#65d9c3')));fig.update_layout(xaxis=dict(visible=False,range=[-1,8]),yaxis=dict(visible=False,range=[-1,8],scaleanchor='x'));chart(fig)
    contact=st.radio('Environment',['Container contact','Containerless levitation']);st.info('용기 표면이 핵생성 경로를 제공할 수 있습니다.' if contact=='Container contact' else '용기 표면에 의한 핵생성 경로를 줄일 수 있으나 결정화를 완전히 방지하지는 않습니다.');st.caption('구조 그림은 개념 모형입니다. 실제 분자 구조, 결정화 속도 또는 용해도를 예측하지 않습니다.')
else:
    st.header('06 / Research Dashboard');df=pd.DataFrame(st.session_state.runs)
    if df.empty:st.info('각 실험실에서 결과 저장 버튼을 눌러 주세요.')
    else:
        st.metric('Saved records',len(df));st.dataframe(df,use_container_width=True);st.download_button('CSV 다운로드',df.to_csv(index=False).encode('utf-8-sig'),'biofield_results.csv','text/csv')
        if 'velocity' in df:
            d=df.dropna(subset=['velocity']);fig=go.Figure(go.Scatter(x=d['radius'],y=d['velocity'],mode='markers',text=d['module'],marker=dict(size=10,color='#65d9c3')));fig.update_layout(xaxis_title='Radius (µm)',yaxis_title='Signed velocity (µm/s)');chart(fig)
        if st.button('저장 결과 초기화'):st.session_state.runs=[];st.rerun()
    st.subheader('Model limitations');st.write('구형 입자, 낮은 레이놀즈수, 선형 자기응답, 단순 정상파를 가정합니다. 브라운 운동, 음향 유동, 세포 운동, 입자 간 상호작용은 제외합니다. 저장은 현재 세션에 한정됩니다.')
    st.subheader('References');st.markdown('[Pamme (2006), Magnetism and microfluidics](https://doi.org/10.1039/B513005K)\n\n[Bruus (2012), Acoustic radiation force on small particles](https://doi.org/10.1039/C2LC21068A)\n\n[Settnes & Bruus (2012), Forces acting on a small particle in an acoustical field](https://doi.org/10.1103/PhysRevE.85.016327)');st.caption('참고문헌은 모형 검토용이며 프리셋 수치의 출처로 사용하지 않았습니다.')
