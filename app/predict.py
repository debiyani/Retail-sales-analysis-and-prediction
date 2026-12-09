
import streamlit as st
import pandas as pd

from models import load_poly_reg




ITEM_TYPES = [
    "Dairy",
    "Soft Drinks",
    "Meat",
    "Fruits and Vegetables",
    "Household",
    "Baking Goods",
    "Snack Foods",
    "Frozen Foods",
    "Breakfast",
    "Health and Hygiene",
    "Hard Drinks",
    "Canned",
    "Breads",
    "Starchy Foods",
    "Others",
    "Seafood"
]

OUTLETS = [
    "OUT010",
    "OUT013",
    "OUT017",
    "OUT018",
    "OUT019",
    "OUT027",
    "OUT035",
    "OUT045",
    "OUT046",
    "OUT049"
]

SIZES = ["Small", "Medium", "High"]

LOCATIONS = ["Tier 1", "Tier 2", "Tier 3"]

OUTLET_TYPES = [
    "Grocery Store",
    "Supermarket Type1",
    "Supermarket Type2",
    "Supermarket Type3"
]



# OUTLET DETAILS

OUTLET_DETAILS = {
    "OUT010": (15, "Medium", "Tier 3", "Grocery Store"),
    "OUT013": (26, "High", "Tier 3", "Supermarket Type1"),
    "OUT017": (6, "Medium", "Tier 2", "Supermarket Type1"),
    "OUT018": (4, "Medium", "Tier 3", "Supermarket Type2"),
    "OUT019": (28, "Small", "Tier 1", "Grocery Store"),
    "OUT027": (28, "Medium", "Tier 3", "Supermarket Type3"),
    "OUT035": (9, "Small", "Tier 2", "Supermarket Type1"),
    "OUT045": (11, "Medium", "Tier 2", "Supermarket Type1"),
    "OUT046": (16, "Small", "Tier 1", "Supermarket Type1"),
    "OUT049": (14, "Medium", "Tier 1", "Supermarket Type1")
}



def one_hot_features(value, categories, prefix):

    return {
        f"{prefix}_{index}": int(category == value)
        for index, category in enumerate(sorted(categories))
    }



st.set_page_config(
    page_title="Sales Prediction",
    page_icon="📈",
    layout="wide"
)

st.title("Sales Prediction")

st.write(
    "Enter product and outlet details to estimate "
    "the expected sales."
)



@st.cache_resource
def load_model():
    return load_poly_reg()


model = load_model()



st.subheader("Product Information")

col1, col2 = st.columns(2)

with col1:

    item_weight = st.number_input(
        "Item Weight",
        min_value=0.1,
        value=12.6,
        step=0.1
    )

    item_visibility = st.number_input(
        "Item Visibility",
        min_value=0.0,
        max_value=1.0,
        value=0.054,
        step=0.01,
        format="%.4f"
    )

    item_type = st.selectbox(
        "Item Type",
        ITEM_TYPES,
        index=ITEM_TYPES.index("Snack Foods")
    )


with col2:

    item_mrp = st.number_input(
        "Item MRP",
        min_value=0.0,
        value=140.0,
        step=1.0
    )

    fat_content = st.selectbox(
        "Item Fat Content",
        ["Low Fat", "Regular"]
    )

    new_item_type = st.selectbox(
        "New Item Type",
        ["Food", "Drinks", "Non-Consumable"]
    )


st.divider()


st.subheader("Outlet Information")

outlet = st.selectbox(
    "Outlet",
    OUTLETS,
    index=OUTLETS.index("OUT035")
)

default_years, default_size, default_location, default_type = (
    OUTLET_DETAILS[outlet]
)

col3, col4, col5, col6 = st.columns(4)


with col3:

    outlet_years = st.number_input(
        "Outlet Age (years)",
        min_value=0,
        max_value=40,
        value=default_years,
        key=f"years_{outlet}"
    )


with col4:

    outlet_size = st.selectbox(
        "Outlet Size",
        SIZES,
        index=SIZES.index(default_size),
        key=f"size_{outlet}"
    )


with col5:

    outlet_location_type = st.selectbox(
        "Outlet Location Type",
        LOCATIONS,
        index=LOCATIONS.index(default_location),
        key=f"location_{outlet}"
    )


with col6:

    outlet_type = st.selectbox(
        "Outlet Type",
        OUTLET_TYPES,
        index=OUTLET_TYPES.index(default_type),
        key=f"type_{outlet}"
    )


st.divider()


_, button_col, _ = st.columns([2, 1, 2])

with button_col:

    predict_clicked = st.button(
        "Predict sales",
        type="primary",
        use_container_width=True
    )


if predict_clicked:

    # Generate input features using the same
    # encoding used during model training.

    input_features = {

        "Item_Weight": item_weight,

        "Item_Visibility": item_visibility,

        "Item_Type": sorted(ITEM_TYPES).index(item_type),

        "Item_MRP": item_mrp,

        "Outlet_Years": outlet_years,

        "Outlet": sorted(OUTLETS).index(outlet),

        **one_hot_features(
            fat_content,
            ["Low Fat", "Regular"],
            "Item_Fat_Content"
        ),

        **one_hot_features(
            outlet_size,
            SIZES,
            "Outlet_Size"
        ),

        **one_hot_features(
            outlet_location_type,
            LOCATIONS,
            "Outlet_Location_Type"
        ),

        **one_hot_features(
            outlet_type,
            OUTLET_TYPES,
            "Outlet_Type"
        ),

        **one_hot_features(
            new_item_type,
            ["Drinks", "Food", "Non-Consumable"],
            "New_Item_Type"
        )
    }


   

    if not hasattr(model, "feature_names_in_"):

        st.error(
            "The loaded model does not contain feature names. "
            "Please verify how the model was trained and saved."
        )

        st.stop()


    expected_features = list(model.feature_names_in_)



    missing_features = [
        feature
        for feature in expected_features
        if feature not in input_features
    ]

    if missing_features:

        st.error(
            f"Missing model features: {missing_features}"
        )

        st.stop()



    extra_features = [
        feature
        for feature in input_features
        if feature not in expected_features
    ]

    if extra_features:

        st.warning(
            f"Unused input features: {extra_features}"
        )



    prediction_input = pd.DataFrame(
        [[input_features[col] for col in expected_features]],
        columns=expected_features
    )



    if prediction_input.isnull().any().any():

        st.error(
            "Input contains missing values. "
            "Please check the input features."
        )

        st.stop()


    if not all(
        pd.api.types.is_numeric_dtype(dtype)
        for dtype in prediction_input.dtypes
    ):

        st.error("Input features must be numeric.")

        st.stop()



    try:

        raw_prediction = float(
            model.predict(prediction_input)[0]
        )

    except Exception as e:

        st.error(f"Prediction failed: {e}")

        st.stop()


   
    MAX_SALES = 14000

    if not pd.notna(raw_prediction):

        st.error("The model returned an invalid prediction.")

        st.stop()


    if raw_prediction < 0 or raw_prediction > MAX_SALES:

        st.error(
            f"The model returned an unrealistic prediction: "
            f"{raw_prediction:,.2f}. "
            "Please verify model preprocessing and input features."
        )

        st.stop()


    predicted_sales = raw_prediction


    estimated_units = (
        predicted_sales / item_mrp
        if item_mrp > 0
        else None
    )


  
    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Estimated item outlet sales",
        f"${predicted_sales:,.2f}"
    )

    m2.metric(
        "Approx. units sold",
        f"{estimated_units:,.0f}"
        if estimated_units is not None
        else "N/A",
        help="Predicted sales divided by Item MRP "
             "(sales = price x units)."
    )

    m3.metric(
        "Item MRP (unit price)",
        f"${item_mrp:,.2f}"
    )



    st.info(
        f"For a **{fat_content}** **{item_type}** item "
        f"({new_item_type}) with MRP **{item_mrp:,.2f}**, "
        f"weight **{item_weight}** and visibility "
        f"**{item_visibility:.4f}**, sold at outlet **{outlet}** "
        f"(a **{outlet_size}** **{outlet_type}** in "
        f"**{outlet_location_type}**, open for "
        f"**{outlet_years}** years), the model estimates "
        f"sales of **{predicted_sales:,.2f}**."
    )
