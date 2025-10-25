import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from scripts.dataloader import load_data
from scripts.datacleaning import (
    remove_extra,
    location_prep


)
# from scripts.visualization import (
#     create_box_plot,
#     create_plot,
#     create_bar_plot,
#     create_pie_plot
# )
# from scripts.stats import (
#     get_summary_stats,
#     calculate_metrics
# )
import streamlit as st
#os.chdir('Week_3_Data_Science_Job_Market_Analysis') #change the working directory
currpath=os.getcwd()
st.write(currpath)
os.chdir('..')
currpath=os.getcwd()
os.chdir('streamlit_app')
st.write(currpath)
st.title("Naukri DataScience jobs")
st.markdown("Exploration of data science related jobs in Naukri")

datapath=os.path.join(currpath,'data','DataScience_jobs.csv')
DS_jobs_df=load_data(datapath)
st.dataframe(DS_jobs_df.tail(10))
st.write(list(DS_jobs_df.columns))
DS_jobs_df=remove_extra(DS_jobs_df)
DS_jobs_df=location_prep(DS_jobs_df)

st.session_state.DS_jobs_df=DS_jobs_df