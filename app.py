import pandas as pd
import plotly.express as px
import streamlit as st

# Set page configuration
st.set_page_config(page_title="Agricultural Data Dashboard", page_icon=":bar_chart:", layout="wide")

# ---- READ EXCEL ----
@st.cache_data
def get_data_from_excel():
    df = pd.read_excel(
        io="agricultural_data_50_rows.xlsx",
        engine="openpyxl"
    )
    # Rename columns to remove spaces
    df.columns = df.columns.str.replace(' ', '_')
    return df

df = get_data_from_excel()

# ---- SIDEBAR ----
st.sidebar.header("Please Filter Here:")
irrigation_practice = st.sidebar.multiselect(
    "Select the Irrigation Practice:",
    options=df["Irrigation_Practice"].unique(),
    default=df["Irrigation_Practice"].unique()
)

fertilizers_used = st.sidebar.multiselect(
    "Select the Fertilizers Used:",
    options=df["Fertilizers_Used"].unique(),
    default=df["Fertilizers_Used"].unique()
)

gender = st.sidebar.multiselect(
    "Select the Gender:",
    options=df["Genders"].unique(),
    default=df["Genders"].unique()
)

df_selection = df.query(
    "Irrigation_Practice == @irrigation_practice & Fertilizers_Used == @fertilizers_used & Genders == @gender"
)

# Check if the dataframe is empty
if df_selection.empty:
    st.warning("No data available based on the current filter settings!")
    st.stop()

# ---- MAINPAGE ----
st.title(":bar_chart: Agricultural Data Dashboard")
st.markdown("##")

# YIELD BY CROPS GROWN [BAR CHART]
yield_by_crop = df_selection.groupby(by=["Crops_Grown"])[["Yield_(tons)"]].sum().sort_values(by="Yield_(tons)")
fig_yield_by_crop = px.bar(
    yield_by_crop,
    x="Yield_(tons)",
    y=yield_by_crop.index,
    orientation="h",
    title="<b>Yield by Crops Grown</b>",
    color_discrete_sequence=["#0083B8"] * len(yield_by_crop),
    template="plotly_white",
)
fig_yield_by_crop.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(showgrid=False)
)

# ADDITIONAL CHART: YIELD BY IRRIGATION PRACTICE
yield_by_irrigation = df_selection.groupby(by=["Irrigation_Practice"])[["Yield_(tons)"]].sum()
fig_yield_by_irrigation = px.bar(
    yield_by_irrigation,
    x=yield_by_irrigation.index,
    y="Yield_(tons)",
    title="<b>Yield by Irrigation Practice</b>",
    color_discrete_sequence=["#008388"] * len(yield_by_irrigation),
    template="plotly_white",
)
fig_yield_by_irrigation.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis=dict(showgrid=False)
)

# MALE-FEMALE RATIO [PIE CHART]
gender_distribution = df_selection["Genders"].value_counts()
fig_gender_pie = px.pie(
    gender_distribution,
    names=gender_distribution.index,
    values=gender_distribution.values,
    title="<b>Male-Female Ratio</b>",
    color_discrete_sequence=px.colors.sequential.Blues
)
fig_gender_pie.update_layout(
    plot_bgcolor="rgba(0,0,0,0)"
)

# Display charts
left_column, right_column = st.columns(2)
left_column.plotly_chart(fig_yield_by_irrigation, use_container_width=True)
right_column.plotly_chart(fig_yield_by_crop, use_container_width=True)

# Display pie chart
st.plotly_chart(fig_gender_pie, use_container_width=True)

# ---- HIDE STREAMLIT STYLE ----
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)
