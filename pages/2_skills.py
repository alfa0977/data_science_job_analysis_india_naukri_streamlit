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

st.set_page_config(page_title="job roles & skills",layout='wide')
st.title("review of job roles and skills")
DS_jobs_df=st.session_state.DS_jobs_df
job_roles=DS_jobs_df.roles.value_counts()[:10]
col1 ,col2=st.columns(2)
#with col1:
with st.expander(label="most used job skills"):
    with st.container(height=400):
        st.pyplot(create_pie_plot(job_roles,"Most in demand job roles"))
#with col2:
    with st.container(height=400):
        st.pyplot(create_barh_plot(job_roles,"Most in demand job roles"),use_container_width=True)
role_percent=job_roles/job_roles.sum()*100
with st.expander(label="percent of different roles",icon="🚨"):
    with st.container(height=500):
        st.pyplot(create_bar_plot(role_percent,"percent population of each role"))
experience_level=DS_jobs_df.experience.value_counts()[:10]
experience_percent=experience_level/experience_level.sum()*100
with st.expander(label='Experience level'):
    st.pyplot(create_barh_plot(experience_percent,"percent population of each level"))
skills_df=DS_jobs_df.skills.str.split(",").explode().str.strip()
top_skills=skills_df.value_counts().head(20)
top_skills_percent=top_skills/top_skills.sum()*100
with st.expander(label="top 20 skills",icon="🔥"):
    st.pyplot(create_bar_plot(top_skills_percent,txt="top 20 skills percentage"))
