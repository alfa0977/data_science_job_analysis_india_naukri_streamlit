import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
from scripts.visualization import (
    create_barh_plot,
    create_line_plot,
    create_bar_plot,
    create_pie_pd,
    create_pie_plot
)

st.set_page_config(page_title="job locations",layout='wide')
st.title("review of job locations")
DS_jobs_df=st.session_state.DS_jobs_df
location_counts=DS_jobs_df.locations.apply(pd.Series).stack().str.strip().value_counts()[:10]
company_count=DS_jobs_df.companies.str.strip().value_counts()[:10]
job_roles=DS_jobs_df.roles.value_counts()[:10]
col1,col2=st.columns(2)
with col1:
    with st.container(height=350):
        st.pyplot(create_pie_plot(location_counts,"Location-Wise Data Scientist Jobs"))
    with st.container(height=350):
        st.pyplot(create_pie_plot(job_roles,"Most in demand job roles"))
with st.container(height=500):
    st.pyplot(create_barh_plot(job_roles,"Most in demand job roles"))

with col2:
    with st.container(height=350):
        st.pyplot(create_bar_plot(company_count,"top employing companies"))
    with st.container(height=350):
        st.pyplot(create_pie_pd(company_count,"top employing companies"))
