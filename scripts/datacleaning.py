import pandas as pd
import numpy as np
import streamlit as st
import os

def remove_extra(df:pd.DataFrame)-> pd.DataFrame:
    #df.isna.sum()
    '''
    to remove null values and duplicates from database
    '''
    with st.expander(label="number of null values in each column:"):
        st.write(df.isna().sum())
    df.dropna(inplace=True)
    df.drop_duplicates(inplace=True)
    return df

def location_prep(df:pd.DataFrame)->pd.DataFrame:
    '''
    to extract different locations in one list
    '''
    df=df.apply(lambda x: x.astype(str).str.lower())
    df.locations=[location.split(',') for location in df.locations]
    dff=df.locations.copy()
    dff=dff.apply(lambda x: x.__len__())
    with st.expander(label="jobs with more locations than one"):
        st.table(df[['roles','locations']][dff>1])
    return df