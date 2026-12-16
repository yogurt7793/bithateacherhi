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
st.write('자성유체의 초상자성은 외부 자기장에 대한 반응과 관련된다. 음의 자기영동은 입자와 매질의 자기감수율 차이가 음수일 때 약한 자기장 방향으로 이동하는 현상이다.')
a,b=st.columns([1,2]);r=a.slider('Radius (µm)',1.,20.,5.);chi=a.slider('Δχ',-.002,.002,-.001,.0001,format='%.4f');g=a.slider('Gradient of B² (T²/m)',0.,5.,1.);eta=a.number_input('Viscosity (Pa·s)',.0001,.1,.001,format='%.5f');v=float(magnetic(r,chi,g,eta));b.metric('Terminal velocity (µm/s)',f'{v:.3f}');b.write('약한 자기장 방향' if v<0 else '강한 자기장 방향' if v>0 else '이동 없음')
t=np.linspace(0,5,61);motion(['Particle'],[v*t],t,[-max(10,abs(v)*6),max(10,abs(v)*6)])
x=np.linspace(.1,20,100);line(x,abs(magnetic(x,chi,g,eta)),'Radius (µm)','Speed (µm/s)');st.latex(r'v\propto r^2\Delta\chi');save([dict(module='Magnetic',particle='Custom',radius=r,chi=chi,gradient=g,eta=eta,velocity=v)])
