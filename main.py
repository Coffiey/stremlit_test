import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Streamlit Testing",
    page_icon="📊", #later in life this would be a pil icon
    layout="wide",
)

# Creating a side bar
st.sidebar.header("Control Panel")
num_points = st.sidebar.slider(
    "number of data points",
    10,
    200,
    50
)
