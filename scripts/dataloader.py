import pandas as pd
import streamlit as st

@st.cache_data
def load_data(datapath='../data/DataScience_jobs.csv'):
    df=pd.read_csv(datapath,index_col=0)
    return df