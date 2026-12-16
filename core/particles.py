from pathlib import Path
import pandas as pd
import streamlit as st
DATA=Path(__file__).resolve().parents[1]/"data"/"particle_properties.csv"
PRESETS={r[0]:tuple(r[1:5]) for r in pd.read_csv(DATA).itertuples(index=False,name=None)}
def particle_editor(name,key):
    r,rho,k,chi=PRESETS[name]
    a,b,c,d=st.columns(4)
    return (a.number_input('Radius (µm)',.1,50.,float(r),key=key+'r'),b.number_input('Density (kg/m³)',500.,2000.,float(rho),key=key+'rho'),c.number_input('Compressibility (TPa⁻¹)',100.,900.,float(k),key=key+'k'),d.number_input('Δχ',-.01,.01,float(chi),format='%.6f',key=key+'chi'))
