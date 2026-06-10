import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ___Page Configuration___
st.set_page_config(
    page_title="Streamlit Testing",
    page_icon="📊", #later in life this would be a pil icon
    layout="wide",
)



# ___Creating a side bar___
st.sidebar.header("Control Panel")
num_points = st.sidebar.slider(
    "number of data points",
    10, # min value
    200, # max value
    50 # default value
)

chart_type = st.sidebar.selectbox(
    "Select Chart Type", # label
    ["Scatter Plot", "Line Chart", "Bar Chart"] # options
)

show_raw = st.sidebar.checkbox("Show Raw Data")



#___Sesion State___
if "run_count" not in st.session_state:
    st.session_state.run_count = 0


# ___Main Layout___
st.title("Intro to Streamlit")
st.markdown("A quick tour of the core patterns.")


# ___Columns___
col1, col2, col3 = st.columns(3)
col1.metric("Data Points", num_points)
col2.metric("Chart Type", chart_type)
col3.metric("Reruns", st.session_state.run_count)


st.divider()

# ___Button and Session state___
if st.button("Generate New Data"):
    st.session_state.run_count += 1
    st.session_state.df = pd.DataFrame({
        "x": range(num_points),
        "y": np.cumsum(np.random.randn(num_points)),
        "category": np.random.choice(["A", "B", "C"], num_points)
    })

# Cache example (load once, not every rerun)
@st.cache_data
def load_sample_data(n):
    return pd.DataFrame({
        "x": range(n),
        "y": np.cumsum(np.random.randn(n)),
        "category": np.random.choice(["A","B","C"], n)
    })

# use session state if it exists, otherwise use cached loader
df = st.session_state.get("df", load_sample_data(num_points))

# ___Chart___
fig = None


if chart_type == "Line Chart":
    fig = px.line(df, x="x", y="y", color="category", title=chart_type)
elif chart_type == "Scatter Plot":
    fig = px.scatter(df, x="x", y="y", color="category", title=chart_type)
elif chart_type == "Bar Chart":
    fig = px.bar(df, x="x", y="y", color="category", title=chart_type)

if fig:
    st.plotly_chart(fig, use_container_width=True)

# ___conditional Rendering___
if show_raw:
    st.subheader("Raw Data")
    st.dataframe(df, use_container_width=True)

#___expander___
with st.expander("About this app"):
        st.markdown("""
    - `st.set_page_config` — must be the first call
    - `st.sidebar` — controls live here
    - `st.session_state` — persists values across reruns (rerun counter, generated df)
    - `st.cache_data` — only reruns the function when inputs change
    - `st.columns` — horizontal layout
    - `st.metric` — KPI cards
    - `st.plotly_chart` — interactive charts
    - `st.button` — triggers a rerun, state change captured via session_state
    """)
 