import streamlit as st
import numpy as np
import plotly.graph_objects as go
def chart(fig):
    fig.update_layout(template='plotly_dark',paper_bgcolor='#092326',plot_bgcolor='#092326',font=dict(family='Consolas, monospace',color='#d8e9e8'),margin=dict(l=45,r=20,t=35,b=45),height=350)
    st.plotly_chart(fig,use_container_width=True)

def line(x,y,xlabel,ylabel,name='Model'):
    fig=go.Figure(go.Scatter(x=x,y=y,name=name,line=dict(color='#65d9c3',width=3)));fig.update_layout(xaxis_title=xlabel,yaxis_title=ylabel);chart(fig)

def motion(names,paths,t,span):
    fig=go.Figure()
    colors=['#65d9c3','#e8b56b','#b9a0f2','#76a9ef']
    for i,(n,p) in enumerate(zip(names,paths)):
        fig.add_trace(go.Scatter(x=[p[0]],y=[i],mode='markers',name=n,marker=dict(size=15,color=colors[i%4])))
    frames=[go.Frame(data=[go.Scatter(x=[p[j]],y=[i]) for i,p in enumerate(paths)],name=str(j)) for j in range(len(t))]
    fig.frames=frames
    fig.update_layout(xaxis=dict(title='Position (µm)',range=span),yaxis=dict(tickvals=list(range(len(names))),ticktext=names,range=[-.6,len(names)-.4]),updatemenus=[dict(type='buttons',buttons=[dict(label='▶ Play',method='animate',args=[None,dict(frame=dict(duration=55,redraw=True),fromcurrent=True)]),dict(label='Pause',method='animate',args=[[None],dict(mode='immediate',frame=dict(duration=0))])])],sliders=[dict(steps=[dict(label=f'{t[j]:.1f}s',method='animate',args=[[str(j)],dict(mode='immediate',frame=dict(duration=0,redraw=True))]) for j in range(0,len(t),5)])]);chart(fig)

def save(rows, page):
    if st.button('실험 결과 저장',key='save_'+page):
        st.session_state.setdefault('runs', []).extend(rows);st.success('현재 세션에 저장했습니다.')
