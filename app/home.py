import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path
from style import headerStyle, kpiStyle, heroStyle, apply_theme


# Data Loading
@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


DATA_PATH = Path(__file__).resolve().parent.parent / 'data' / 'cleaned_sales_data.csv'
df = load_data(str(DATA_PATH))


# Page Configuration
st.set_page_config(
    page_title='Retail Sales Analysis and Prediction',
    page_icon='📈',
    layout='wide',
    initial_sidebar_state='expanded'
)
apply_theme()



# Home Page
def Home():

    # Project Header
    st.header(':blue[Retail Sales] :green[Analysis] :blue[and] :red[Prediction]')
    st.write(
        'Explore retail sales performance, understand business trends '
        'and predict sales using machine learning.'
    )

    st.divider()

    # KPIs
    st.markdown(headerStyle('Business Overview'), unsafe_allow_html=True)

    total_sales = df['Item_Outlet_Sales'].sum()
    average_sales = df['Item_Outlet_Sales'].mean()
    average_item_mrp = df['Item_MRP'].mean()
    no_of_unique_items = df['Item_Type'].nunique()
    no_of_unique_outlets = df['Outlet_Type'].nunique()

    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

    with kpi1:
        st.markdown(
            kpiStyle('Total Sales', f'${total_sales:,.2f}'),
            unsafe_allow_html=True
        )

    with kpi2:
        st.markdown(
            kpiStyle('Average Sales', f'${average_sales:,.2f}'),
            unsafe_allow_html=True
        )

    with kpi3:
        st.markdown(
            kpiStyle('Item Categories', no_of_unique_items),
            unsafe_allow_html=True
        )

    with kpi4:
        st.markdown(
            kpiStyle('Outlet Types', no_of_unique_outlets),
            unsafe_allow_html=True
        )

    with kpi5:
        st.markdown(
            kpiStyle('Average Item MRP', f'${average_item_mrp:,.2f}'),
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown(headerStyle('Sales Snapshot'), unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        item_sales = (
            df.groupby('Item_Type')['Item_Outlet_Sales']
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig1 = px.bar(
            item_sales,
            x='Item_Type',
            y='Item_Outlet_Sales',
            title='Sales by Item Category',
            labels={
                'Item_Type': 'Item Category',
                'Item_Outlet_Sales': 'Total Sales'
            }
        )

        fig1.update_layout(
            xaxis_title=None,
            yaxis_title='Total Sales'
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        outlet_sales = (
            df.groupby('Outlet_Type')['Item_Outlet_Sales']
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig2 = px.bar(
            outlet_sales,
            x='Outlet_Type',
            y='Item_Outlet_Sales',
            title='Sales by Outlet Type',
            labels={
                'Outlet_Type': 'Outlet Type',
                'Item_Outlet_Sales': 'Total Sales'
            }
        )

        fig2.update_layout(
            xaxis_title=None,
            yaxis_title='Total Sales'
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

# Navigation
pages = {
    ':yellow[Sales Insights]': [
        st.Page(Home, title='Home', icon='🏠', default=True),
        st.Page('analysis.py', title='Analysis', icon='📊'),
        st.Page('predict.py', title='Predict', icon='🤖')
    ]
}

pg = st.navigation(pages, position='top')
pg.run()
