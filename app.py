
import streamlit as st
import pandas as pd
import pickle
import time


# Page Configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS for Compact UI
st.html("""
    <style>

        /* Main Page Padding */
        .block-container {
            padding-top: 4.5rem;
            padding-bottom: 1rem;
        }

        /* Main Title */
        .main-title {
            font-size: 30px;
            font-weight: 700;
            text-align: center;
            margin: 0 0 10px 0;
        }

        /* About Us Paragraph */
        .about-us {
            font-size: 16px;
            line-height: 1.6;
            text-align: justify;
            margin: 5px 0;
        }

        /* Reduce Vertical Spacing */
        div[data-testid="stVerticalBlock"] {
            gap: 0.7rem;
        }

        /* Reduce Divider Spacing */
        hr {
            margin-top: 10px !important;
            margin-bottom: 10px !important;
        }

        /* Prediction Heading */
        .prediction-title {
            font-size: 24px;
            font-weight: 600;
            margin: 0;
        }

        /* Predicted Price */
        .predicted-price {
            font-size: 38px;
            font-weight: 700;
            color: #28a745;
            margin: 5px 0;
        }

        /* Price in Crore */
        .price-crore {
            font-size: 20px;
            font-weight: 500;
            margin: 0;
        }

        /* Prediction Description */
        .prediction-description {
            font-size: 15px;
            color: gray;
            margin: 5px 0;
        }

        /* Disclaimer */
        .disclaimer {
            text-align: center;
            font-size: 15px;
            color: gray;
        }

    </style>
""")


# Load Trained Machine Learning Model
@st.cache_resource
def load_model():
    with open("House_Price_Prediction_Model.pkl", "rb") as file:
        return pickle.load(file)
model = load_model()

# Main Page Title
st.html("""
    <div class="main-title">
        House Price Prediction using Linear Regression
    </div>
""")


# Center Aligned Image
st.html("""
    <div style="display: flex; justify-content: center;">
        <img src="https://miro.medium.com/0*6odQHEjAdp40W2Nc.png"
             style="width: 350px;
                    max-width: 100%;
                    border-radius: 10px;">
    </div>
""")


# About Us
st.html("""
    <div class="about-us">
        <b>House Price Prediction using Linear Regression</b>
        is a machine learning-powered application. Built using Python, 
        Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Pickle, and Streamlit, 
        it provides an interactive platform for predicting property prices based 
        on BHK, property size, floor number, and property age.
    </div>
""")


# Sidebar - Property Details
st.sidebar.header("🏠 Property Details")

st.sidebar.write("Select your property specifications.")


# Feature 1 - BHK
bhk = st.sidebar.selectbox(
    "BHK",
    options=list(range(1, 6))
)


# Feature 2 - Size in Square Feet
size = st.sidebar.selectbox(
    "Size in Square Feet",
    options=list(range(
        bhk * 650 + 100,
        bhk * 650 + 500,
        25
    ))
)


# Feature 3 - Age of Property
age = st.sidebar.selectbox(
    "Age of Property (Years)",
    options=list(range(1, 36))
)


# Feature 4 - Floor Number
floor = st.sidebar.selectbox(
    "Floor Number",
    options=list(range(0, 31))
)


st.sidebar.divider()


# Predict Button
predict_button = st.sidebar.button(
    "Predict",
    type="primary",
    use_container_width=True
)


# House Price Prediction
if predict_button:

    # Prepare Input Data
    input_data = pd.DataFrame({
        "BHK": [bhk],
        "Size_in_SqFt": [size],
        "Floor_No": [floor],
        "Age_of_Property": [age]
    })

    # Predict House Price
    predicted_price = model.predict(input_data)[0]

    st.divider()

    # Display Predicted Price in Center
    st.html(f"""
        <div style="text-align: center; padding: 5px;">

            <div class="prediction-title">
                Estimated House Price
            </div>

            <div class="predicted-price">
                ₹{predicted_price:,.2f} Lakhs
            </div>

            <div class="price-crore">
                ₹{predicted_price / 100:,.2f} Crore
            </div>

            <div class="prediction-description">
                Predicted using Linear Regression
            </div>

        </div>
    """)

    # Disclaimer
    st.html("""
        <div class="disclaimer">
            Disclaimer: Predicted prices may be inaccurate. Always verify actual market values before making decisions.
        </div>
    """)
