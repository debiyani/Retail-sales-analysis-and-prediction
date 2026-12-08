import streamlit as st
import pandas as pd
from style import headerStyle, kpiStyle
import plotly.express as px


# Cache data
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df

df = pd.read_csv('F:\Retail sales analysis and prediction\data\cleaned_sales_data.csv')


# Page Configuration
st.set_page_config(
    page_title = 'Retail Sales Analysis and Prediction',
    page_icon = '💵',
    layout = 'wide',
    initial_sidebar_state = 'expanded'
    
)

st.title('Retail Sales Analysis and Prediction')

st.markdown(headerStyle('KPI'), unsafe_allow_html = True)

total_sales = df['Item_Outlet_Sales'].sum()
average_sales = df['Item_Outlet_Sales'].mean()
average_item_mrp = df['Item_MRP'].mean()
no_of_unique_items = df['Item_Type'].nunique()
no_of_unique_outlets = df['Outlet_Type'].nunique()

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

with kpi1:
    st.markdown(kpiStyle('Total Sales', f'${total_sales:.2f}'), unsafe_allow_html = True)

with kpi2:
    st.markdown(kpiStyle('Average Sales', f'${average_sales:.2f}'), unsafe_allow_html = True)

with kpi3:
    st.markdown(kpiStyle('Item Type', no_of_unique_items), unsafe_allow_html = True)
with kpi4:
    st.markdown(kpiStyle('Outlet Type', no_of_unique_outlets), unsafe_allow_html = True)
with kpi5:
    st.markdown(kpiStyle('Average Item MRP', f'${average_item_mrp:.2f}'), unsafe_allow_html = True)

