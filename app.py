import streamlit as st
import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# Set page configuration
st.set_page_config(
    page_title="Iris Species Classifier",
    page_icon="🌸",
    layout="wide"
)

# Title and description
st.title("🌸 Iris Species Classifier")
st.markdown("""
This interactive machine learning app predicts the species of Iris flowers based on their measurements.
Adjust the sliders below to see real-time predictions!
""")

# Load and prepare data
@st.cache_data
def load_data():
    iris = load_iris()
    X = pd.DataFrame(iris.data, columns=iris.feature_names)
    y = iris.target
    return X, y, iris.target_names

@st.cache_resource
def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)
    return model, accuracy

# Load data and train model
X, y, target_names = load_data()
model, accuracy = train_model(X, y)

st.sidebar.header("📊 Model Information")
st.sidebar.metric("Model Accuracy", f"{accuracy*100:.2f}%")
st.sidebar.markdown("""**Model Type:** Random Forest Classifier\n**Dataset:** Iris Dataset (150 samples)""")

# Create two columns
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🔧 Input Features")
    
    # Create input sliders
    sepal_length = st.slider(
        "Sepal Length (cm)",
        float(X['sepal length (cm)'].min()),
        float(X['sepal length (cm)'].max()),
        float(X['sepal length (cm)'].mean())
    )
    
    sepal_width = st.slider(
        "Sepal Width (cm)",
        float(X['sepal width (cm)'].min()),
        float(X['sepal width (cm)'].max()),
        float(X['sepal width (cm)'].mean())
    )
    
    petal_length = st.slider(
        "Petal Length (cm)",
        float(X['petal length (cm)'].min()),
        float(X['petal length (cm)'].max()),
        float(X['petal length (cm)'].mean())
    )
    
    petal_width = st.slider(
        "Petal Width (cm)",
        float(X['petal width (cm)'].min()),
        float(X['petal width (cm)'].max()),
        float(X['petal width (cm)'].mean())
    )

with col2:
    st.subheader("🎯 Prediction")
    
    # Make prediction
    input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction = model.predict(input_data)
    prediction_proba = model.predict_proba(input_data)
    
    # Display prediction
    predicted_species = target_names[prediction[0]]
    confidence = prediction_proba[0][prediction[0]] * 100
    
    st.success(f"**Predicted Species:** {predicted_species.title()}")
    st.metric("Confidence", f"{confidence:.2f}%")
    
    # Display all probabilities
    st.subheader("📈 Class Probabilities")
    for i, species in enumerate(target_names):
        prob = prediction_proba[0][i] * 100
        st.progress(prediction_proba[0][i])
        st.text(f"{species.title()}: {prob:.2f}%")

# Dataset exploration
st.markdown("---")
st.subheader("📚 Dataset Exploration")

tab1, tab2 = st.tabs(["Sample Data", "Statistics"])

with tab1:
    st.dataframe(X.head(10), use_container_width=True)

with tab2:
    st.write(X.describe())

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Built with Streamlit & scikit-learn | REVA University Day-0 Project</p>
</div>
""", unsafe_allow_html=True)
