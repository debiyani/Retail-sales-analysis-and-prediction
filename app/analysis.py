import streamlit as st
import pandas as pd
from style import headerStyle, kpiStyle
import plotly.express as px
from pathlib import Path


# Page Configuration
st.set_page_config(
    page_title = 'Retail Sales Analysis and Prediction',
    page_icon = '💵',
    layout = 'wide',
    initial_sidebar_state = 'expanded'
    
)


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / 'data' / 'cleaned_sales_data.csv'

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()





# Sidebar
st.sidebar.header('Filter Data')

items = sorted(df['Item_Type'].unique())
items_data = st.sidebar.multiselect(
    'Item Type',
    options=items,
    default=items
)

outlets_size = sorted(df['Outlet_Size'].unique())
outlets_size_data = st.sidebar.multiselect(
    'Outlet Size',
    options = outlets_size,
    default = outlets_size
)
fat = sorted(df['Item_Fat_Content'].unique())
fat_data = st.sidebar.multiselect(
    'Item Fat Content',
    options = fat,
    default = fat
)

outlets_loc = sorted(df['Outlet_Location_Type'].unique())
outlets_loc_data = st.sidebar.multiselect(
    'Outlet Location Type',
    options = outlets_loc,
    default = outlets_loc
)

filtered_df = df[
    (df['Item_Type'].isin(items_data)) &
    (df['Outlet_Size'].isin(outlets_size_data)) &
    (df['Item_Fat_Content'].isin(fat_data)) &
    (df['Outlet_Location_Type'].isin(outlets_loc_data))
]

if filtered_df.empty:
    st.warning('No data selected')
    st.stop()


tab_overview, tab_product, tab_outlet, tab_top_bottom, raw_data = st.tabs(
    ['Overview', 'Product Analysis', 'Outlet Analysis','Top/Bottom Sales', 'Raw Data']
)

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()
    
with tab_overview:
    left, right = st.columns(2)

    with left:
        st.subheader('Sales Contribution by Item Type')
        item_sales = (
            filtered_df.groupby('Item_Type')['Item_Outlet_Sales']
            .sum()
            .reset_index()
        )

        fig = px.pie(
            item_sales,
            names='Item_Type',
            values='Item_Outlet_Sales',
        )

        st.plotly_chart(fig, use_container_width=True, key='sales_by_item')

    with right:
        st.subheader('Sales by Outlet Type')

        outlet_sales = (
            filtered_df.groupby('Outlet_Type')['Item_Outlet_Sales']
            .sum()
            .reset_index()
        )

        fig = px.bar(
            outlet_sales,
            x='Outlet_Type',
            y='Item_Outlet_Sales',
            color='Item_Outlet_Sales',
            labels={
                'Outlet_Type': 'Outlet Type',
                'Item_Outlet_Sales': 'Total Sales'
            },
            color_continuous_scale='Blugrn'
        )
        st.plotly_chart(fig, use_container_width=True, key='sales_by_outlet_type')
    st.divider()

    with left:
        st.subheader('Sales Distribution')

        fig = px.histogram(
            filtered_df,
            x='Item_Outlet_Sales',
            nbins=30,
            labels={
                'Item_Outlet_Sales': 'Item Outlet Sales',
                'count': 'Number of Records'
            },
            color_discrete_sequence=['#636EFA']
        )

        fig.update_layout(
            height=400,
            xaxis_title='Item Outlet Sales',
            yaxis_title='Number of Records'
        )

        st.plotly_chart(fig, use_container_width=True, key='sales_distribution')
        
    with right:
        st.subheader('Average Sales by Outlet Location')

        location_avg_sales = (
            filtered_df.groupby('Outlet_Location_Type')
            .agg(
                Average_Sales=('Item_Outlet_Sales', 'mean')
            )
            .reset_index()
        )

        fig = px.bar(
            location_avg_sales,
            x='Outlet_Location_Type',
            y='Average_Sales',
            color='Average_Sales',
            color_continuous_scale='Blues',
            labels={
                'Outlet_Location_Type': 'Outlet Location',
                'Average_Sales': 'Average Sales'
            }
        )

        fig.update_layout(
            height=400,
            coloraxis_showscale=False,
            xaxis_title=None,
            yaxis_title='Average Sales'
        )

        st.plotly_chart(fig, use_container_width=True, key='avg_sales')
        
with tab_product:

    left, right = st.columns(2)

    # Sales by Item Type
    with left:
        st.subheader('Sales by Item Type')

        item_type_sales = (
            filtered_df.groupby('Item_Type')['Item_Outlet_Sales']
            .sum()
            .reset_index()
            .sort_values('Item_Outlet_Sales')
        )

        fig = px.bar(
            item_type_sales,
            x='Item_Outlet_Sales',
            y='Item_Type',
            orientation='h',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues',
            labels={
                'Item_Outlet_Sales': 'Total Sales',
                'Item_Type': 'Item Type'
            }
        )

        fig.update_layout(
            height=600,
            coloraxis_showscale=False,
            yaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True, key ='sales_by_item_type')


    with right:
        st.subheader('Sales by Item Fat Content')

        fat_sales = (
            filtered_df.groupby('Item_Fat_Content')['Item_Outlet_Sales']
            .sum()
            .reset_index()
        )

        fig = px.pie(
            fat_sales,
            names='Item_Fat_Content',
            values='Item_Outlet_Sales',
            hole=0.65,
            color_discrete_sequence=px.colors.sequential.Blugrn_r
        )

        fig.update_traces(
            textinfo='percent+label',
            hovertemplate='%{label}<br>Sales: %{value:,.2f}<br>Share: %{percent}<extra></extra>'
        )

        fig.update_layout(height=600)

        st.plotly_chart(fig, use_container_width=True, key='sales_by_fat_content')


    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader('Item MRP vs Sales')

        fig = px.scatter(
            filtered_df,
            x='Item_MRP',
            y='Item_Outlet_Sales',
            color='Item_Fat_Content',
            opacity=0.6,
            labels={
                'Item_MRP': 'Item MRP',
                'Item_Outlet_Sales': 'Item Outlet Sales',
                'Item_Fat_Content': 'Fat Content'
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(fig, use_container_width=True, key='mrp_vs_sales')


    # Visibility vs Sales
    with right:
        st.subheader('Item Visibility vs Sales')

        fig = px.scatter(
            filtered_df,
            x='Item_Visibility',
            y='Item_Outlet_Sales',
            color='Item_Type',
            opacity=0.6,
            labels={
                'Item_Visibility': 'Item Visibility',
                'Item_Outlet_Sales': 'Item Outlet Sales',
                'Item_Type': 'Item Type'
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(fig, use_container_width=True, key ='vis_vs_sales')


   

with tab_outlet:

    left, right = st.columns(2)

    # Sales by Outlet Size
    with left:
        st.subheader('Sales by Outlet Size')

        size_sales = (
            filtered_df.groupby('Outlet_Size')['Item_Outlet_Sales']
            .sum()
            .reset_index()
        )

        fig = px.pie(
            size_sales,
            names='Outlet_Size',
            values='Item_Outlet_Sales',
            hole=0.65,
            color_discrete_sequence=px.colors.sequential.BuPu_r
        )

        fig.update_traces(textinfo='percent+label')

        fig.update_layout(height=450)

        st.plotly_chart(fig, use_container_width=True, key='out_size')


    with right:
        st.subheader('Sales by Location Tier')

        location_sales = (
            filtered_df.groupby('Outlet_Location_Type')['Item_Outlet_Sales']
            .sum()
            .reset_index()
        )

        fig = px.bar(
            location_sales,
            x='Outlet_Location_Type',
            y='Item_Outlet_Sales',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues',
            labels={
                'Outlet_Location_Type': 'Location Tier',
                'Item_Outlet_Sales': 'Total Sales'
            }
        )

        fig.update_layout(
            height=450,
            coloraxis_showscale=False,
            xaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True, key = 'loc_sales')


    st.divider()
    
    left, right = st.columns(2)
    with left:
        st.subheader('Sales by Individual Outlet')

        individual_sales = (
            filtered_df.groupby('Outlet_Identifier')['Item_Outlet_Sales']
            .sum()
            .reset_index()
            .sort_values('Item_Outlet_Sales')
        )

        fig = px.bar(
            individual_sales,
            x='Item_Outlet_Sales',
            y='Outlet_Identifier',
            orientation='h',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues',
            labels={
                'Outlet_Identifier': 'Outlet',
                'Item_Outlet_Sales': 'Total Sales'
            }
        )

        # fig.update_layout(
        #     height=450,
        #     coloraxis_showscale=False,
        #     yaxis_title=None
        # )

        st.plotly_chart(fig, use_container_width=True, key ='ind_outlet')


    with right:
        st.subheader('Average Sales by Outlet Establishment Year')

        establishment_sales = (
            filtered_df.groupby('Outlet_Establishment_Year')
            .agg(
                Average_Sales=('Item_Outlet_Sales', 'mean'),
                Total_Sales=('Item_Outlet_Sales', 'sum')
            )
            .reset_index()
            .sort_values('Outlet_Establishment_Year')
        )

        fig = px.bar(
            establishment_sales,
            x='Outlet_Establishment_Year',
            y='Average_Sales',
            color='Average_Sales',
            color_continuous_scale='Blues',
            labels={
                'Outlet_Establishment_Year': 'Establishment Year',
                'Average_Sales': 'Average Sales'
            }
        )

        # fig.update_layout(
        #     height=450,
        #     coloraxis_showscale=False,
        #     xaxis_title='Establishment Year',
        #     yaxis_title='Average Sales'
        # )

        st.plotly_chart(fig, use_container_width=True, key='estd_year')


with tab_top_bottom:

    top_n = st.slider(
        'Number of results to display',
        min_value=3,
        max_value=10,
        value=5,
        key='top_bottom_n'
    )

    # Product rankings
    product_sales = (
        filtered_df.groupby('Item_Type')['Item_Outlet_Sales']
        .sum()
        .reset_index()
    )

    # Outlet rankings
    outlet_sales_rank = (
        filtered_df.groupby('Outlet_Identifier')['Item_Outlet_Sales']
        .sum()
        .reset_index()
    )

    left, right = st.columns(2)

    with left:
        st.subheader(f'Top {top_n} Item Types')

        top_products = (
            product_sales.nlargest(top_n, 'Item_Outlet_Sales')
            .sort_values('Item_Outlet_Sales')
        )

        fig = px.bar(
            top_products,
            x='Item_Outlet_Sales',
            y='Item_Type',
            orientation='h',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues'
        )

        fig.update_layout(
            height=450,
            coloraxis_showscale=False,
            yaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader(f'Bottom {top_n} Item Types')

        bottom_products = (
            product_sales.nsmallest(top_n, 'Item_Outlet_Sales')
            .sort_values('Item_Outlet_Sales')
        )

        fig = px.bar(
            bottom_products,
            x='Item_Outlet_Sales',
            y='Item_Type',
            orientation='h',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues'
        )

        fig.update_layout(
            height=450,
            coloraxis_showscale=False,
            yaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader(f'Top {top_n} Outlets')

        top_outlets = (
            outlet_sales_rank.nlargest(top_n, 'Item_Outlet_Sales')
            .sort_values('Item_Outlet_Sales')
        )

        fig = px.bar(
            top_outlets,
            x='Item_Outlet_Sales',
            y='Outlet_Identifier',
            orientation='h',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues'
        )

        fig.update_layout(
            height=450,
            coloraxis_showscale=False,
            yaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader(f'Bottom {top_n} Outlets')

        bottom_outlets = (
            outlet_sales_rank.nsmallest(top_n, 'Item_Outlet_Sales')
            .sort_values('Item_Outlet_Sales')
        )

        fig = px.bar(
            bottom_outlets,
            x='Item_Outlet_Sales',
            y='Outlet_Identifier',
            orientation='h',
            color='Item_Outlet_Sales',
            color_continuous_scale='Blues'
        )

        fig.update_layout(
            height=450,
            coloraxis_showscale=False,
            yaxis_title=None
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader('Sales Contribution by Item Type and Outlet Type')

    sales_tree = (
        filtered_df.groupby(
            ['Item_Type', 'Outlet_Type']
        )['Item_Outlet_Sales']
        .sum()
        .reset_index()
    )

    fig = px.treemap(
        sales_tree,
        path=['Item_Type', 'Outlet_Type'],
        values='Item_Outlet_Sales',
        color='Item_Outlet_Sales',
        color_continuous_scale='Blues'
    )

    fig.update_layout(height=600)

    st.plotly_chart(fig, use_container_width=True)
    


with raw_data:

    with st.form('Search Form'):
        search_text = st.text_input(
            'Search Data',
            placeholder='Eg: Dairy, OUT013, FDA15'
        )

        submitted = st.form_submit_button('Search')

    if submitted:

        if search_text.strip():

            search_df = filtered_df[
                filtered_df[
                    ['Item_Identifier', 'Item_Type', 'Outlet_Identifier']
                ]
                .astype('string')
                .apply(
                    lambda col: col.str.contains(
                        search_text,
                        case=False,
                        na=False,
                        regex=False
                    )
                )
                .any(axis=1)
            ]

        else:
            search_df = filtered_df

    else:
        search_df = filtered_df

    st.dataframe(
        search_df,
        use_container_width=True,
        hide_index=True
    )