import streamlit as st
import os
from PIL import Image
import subprocess

st.set_page_config(page_title="Smart Drainage AI", layout="wide")

st.title(" Smart Drainage AI System Dashboard")

# Sidebar
st.sidebar.title("Controls")

if st.sidebar.button(" Run Full Pipeline"):
    st.write("Running pipeline... Please wait ⏳")
    subprocess.run(["python", "main.py"])
    st.success("Pipeline Completed!")

# Load Image Function
def load_img(path):
    if os.path.exists(path):
        return Image.open(path)
    return None

st.subheader(" Results")

col1, col2 = st.columns(2)

with col1:
    img = load_img("output/maps/1_dtm.png")
    if img:
        st.image(img, caption="DTM Map")

    img = load_img("output/maps/2_slope.png")
    if img:
        st.image(img, caption="Slope Map")

with col2:
    img = load_img("output/maps/3_flood_map.png")
    if img:
        st.image(img, caption="Flood Map")

    img = load_img("output/maps/4_drainage_map.png")
    if img:
        st.image(img, caption="Drainage Network")

st.subheader(" Advanced Outputs")

img = load_img("output/maps/5_3d_terrain.png")
if img:
    st.image(img, caption="3D Terrain")

gif = "output/maps/flood_animation.gif"
if os.path.exists(gif):
    st.image(gif, caption="Flood Simulation")

st.subheader(" Model Performance")

import json
if os.path.exists("output/results/summary.json"):
    with open("output/results/summary.json") as f:
        data = json.load(f)

    st.metric("Accuracy", round(data["accuracy"], 3))
    st.metric("Precision", round(data["precision"], 3))
    st.metric("Recall", round(data["recall"], 3))
    st.metric("F1 Score", round(data["f1_score"], 3))