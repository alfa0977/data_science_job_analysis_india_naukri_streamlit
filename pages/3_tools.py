import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from operator import itemgetter
from scripts.visualization import (
    create_barh_plot,
    create_barh_plot_dic,
    create_line_plot,
    create_bar_plot,
    create_pie_pd,
    create_pie_plot,
    create_bar_plot_dic,
    create_barh_plot_dic
)

st.set_page_config(page_title="skill tools in deep",layout='wide')
st.title("skill aspects in depth")
DS_jobs_df=st.session_state.DS_jobs_df
skl_df=pd.DataFrame(DS_jobs_df.skills.apply(pd.Series).stack().value_counts()).reset_index()
skl_df.columns=["skills","count"]
with st.expander(label="skill count"):
    st.dataframe(skl_df.head())
col1 , col2 =st.columns(2)
datascience={}
datascience['statistics']=skl_df['count'][skl_df['skills'].str.contains("stat",regex=True)].sum()
datascience['machine_learning']=skl_df['count'][skl_df['skills'].str.contains("machine |^ml",regex=True)].sum()
datascience['data_analysis']=skl_df['count'][skl_df['skills'].str.contains("data ana",regex=True)].sum()
datascience['data_mining']=skl_df['count'][skl_df['skills'].str.contains('mining',regex=True)].sum()
datascience['nlp']=skl_df['count'][skl_df['skills'].str.contains('nlp|natural',regex=True)].sum()
datascience['computer_vision']=skl_df['count'][skl_df['skills'].str.contains('vision',regex=True)].sum()
datascience['deep_learning']=skl_df['count'][skl_df['skills'].str.contains('deep learning',regex=True)].sum()
datascience['big_data']=skl_df['count'][skl_df['skills'].str.contains('big',regex=True)].sum()
datascience=dict(sorted(datascience.items(),key=itemgetter(1),reverse=True))
#dss=pd.DataFrame(data=datascience)
#f=pd.DataFrame()
with col1:
    with st.expander(label="data science tool categories"):
        with st.container(border=True,height=250):
            st.pyplot(create_bar_plot_dic(datascience,"Data science categories and numbers"))
languages={}
languages['python']=skl_df['count'][skl_df['skills'].str.contains("python",regex=True)].sum()
languages['r']=skl_df['count'][skl_df['skills'].str.contains("^r$",regex=True)].sum()
languages['matlab']=skl_df['count'][skl_df['skills'].str.contains('matlab',regex=True)].sum()
languages['java']=skl_df['count'][skl_df['skills'].str.contains('java',regex=True)].sum()
languages["c++"]=skl_df["count"][skl_df['skills'].str.contains('c\+', regex=True)].sum()
languages["sas"]=skl_df["count"][skl_df['skills'].str.contains('sas', regex=True)].sum()

sql=skl_df[skl_df['skills'].str.contains('sql',regex=True)]
languages['sql']=sql['count'][~sql['skills'].str.contains('nosql',regex=True)].sum()
languages=dict(sorted(languages.items(), key=itemgetter(1),reverse=True))
with col2:
    with st.expander(label="data science most wanted programming languages"):
        with st.container(border=True,height=250):
            st.pyplot(create_bar_plot_dic(languages,txt='most used languages'))


framework={}
framework["tensorflow"]=skl_df['count'][skl_df["skills"].str.contains("tensor",regex=True)].sum()
framework["pytorch"]=skl_df['count'][skl_df["skills"].str.contains("torch",regex=True)].sum()
framework["keras"]=skl_df['count'][skl_df['skills'].str.contains('keras',regex=True)].sum()
framework["jax"]=skl_df['count'][skl_df['skills'].str.contains('jax',regex=True)].sum()
framework['scikit-learn']=skl_df['count'][skl_df['skills'].str.contains('scikit',regex=True)].sum()
framework=dict(sorted(framework.items(),key=itemgetter(1),reverse=True))
with col1:
    with st.expander(label="data science deep learning Frameworks"):
        with st.container(border=True,height=250):
            st.pyplot(create_bar_plot_dic(framework,txt='most used deeplearning frameworks'))

clouds={}
clouds['aws']=skl_df['count'][skl_df['skills'].str.contains('aws|amazon',regex=True)].sum()
clouds['azure']=skl_df['count'][skl_df['skills'].str.contains('azure',regex=True)].sum()
clouds['gcp']=skl_df['count'][skl_df['skills'].str.contains('gcp',regex=True)].sum()

clouds=dict(sorted(clouds.items(),key=itemgetter(1),reverse=True))

with col2:    
    with st.expander(label="data science most wanted cloud services"):
        with st.container(border=True,height=250):
            st.pyplot(create_bar_plot_dic(clouds,txt='most used cloud services'))


bigdata={}
bigdata["spark"]=skl_df["count"][skl_df['skills'].str.contains('spark', regex=True)].sum()
bigdata["hadoop"]=skl_df["count"][skl_df['skills'].str.contains('hadoop', regex=True)].sum()
bigdata["hive"]=skl_df["count"][skl_df['skills'].str.contains('hive', regex=True)].sum()
bigdata["kafka"]=skl_df["count"][skl_df['skills'].str.contains('kafka', regex=True)].sum()

# Sort
bigdata=dict(sorted(bigdata.items(), key=itemgetter(1),reverse=True))

with st.expander(label="data science big data handling"):
        with st.container(border=True,height=500):
            st.pyplot(create_bar_plot_dic(bigdata,txt='most used big data services'))


visualisation={}
visualisation['tableau']=skl_df['count'][skl_df['skills'].str.contains('tableau',regex=True)].sum()
visualisation['power_bi']=skl_df['count'][skl_df['skills'].str.contains('power bi|powerbi',regex=True)].sum()
visualisation['plotly_dash']=skl_df['count'][skl_df['skills'].str.contains('plotly|dash',regex=True)].sum()
visualisation['looker']=skl_df['count'][skl_df['skills'].str.contains('looker',regex=True)].sum()
visualisation['qlik']=skl_df['count'][skl_df['skills'].str.contains('qlik',regex=True)].sum()

visualisation=dict(sorted(visualisation.items(),key=itemgetter(1),reverse=True))
with st.expander(label="data science visualization tools"):
        with st.container(border=True,height=500):
            st.pyplot(create_barh_plot_dic(visualisation,txt='most used visualization services'))
