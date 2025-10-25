from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
import umap
import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="data clustering",layout="wide")
st.title('clustering')

DS_jobs_df=st.session_state.DS_jobs_df
st.warning("line14")
# Step 1: Clean locations (remove brackets if needed)
# Step 1: Convert location list to string
DS_jobs_df['locations_clean'] = DS_jobs_df['locations'].apply(lambda x: ', '.join(x) if isinstance(x, list) else str(x))
st.warning("line18")
# Force locations_clean to be string
DS_jobs_df['locations_clean'] = DS_jobs_df['locations_clean'].astype(str)
st.warning("line21")
# Step 2: Vectorize locations
vectorizer = CountVectorizer()
location_vectors = vectorizer.fit_transform(DS_jobs_df['locations_clean']).toarray()
locvec=vectorizer.fit_transform(DS_jobs_df['locations_clean'])
# Step 3a: PCA reduction
pca = PCA(n_components=2)
location_pca = pca.fit_transform(location_vectors)

# Step 3b: UMAP reduction
reducer = umap.UMAP(n_components=2, random_state=42)
location_umap = reducer.fit_transform(location_vectors)

# Step 4: Clustering (example with KMeans)
kmeans_pca = KMeans(n_clusters=5, random_state=42).fit(location_pca)  # 1 cluster because same location
kmeans_umap = KMeans(n_clusters=3, random_state=42).fit(location_umap)

# Step 5: Visualization
fig, axs = plt.subplots(1, 2, figsize=(12, 5))

# PCA plot
axs[0].scatter(location_pca[:, 0], location_pca[:, 1], c=kmeans_pca.labels_, cmap='viridis')
axs[0].set_title('PCA Clustering on Locations')

# UMAP plot
axs[1].scatter(location_umap[:, 0], location_umap[:, 1], c=kmeans_umap.labels_, cmap='viridis')
axs[1].set_title('UMAP Clustering on Locations')
st.pyplot(fig)