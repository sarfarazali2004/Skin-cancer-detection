
import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Skin Cancer Classification",
    page_icon="🔬",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🔬 Skin Cancer Classification")
st.write("Upload a skin lesion image to classify it as Benign or Malignant.")

# -----------------------------
# Load Model
# -----------------------------
@st.cache_resource
def load_model():
    return tf.keras.models.load_model("skin_cancer_model.h5")

model = load_model()

# -----------------------------
# Image Upload
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload a skin lesion image",
    type=["jpg", "jpeg", "png"]
)

# -----------------------------
# Prediction
# -----------------------------
if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    # Resize image
    img = image.resize((224, 224))

    # Convert image to array
    img_array = np.array(img)

    # Normalize
    img_array = img_array / 255.0

    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction
    prediction = model.predict(img_array)[0][0]

    # Classification
    if prediction >= 0.5:
        predicted_class = "Malignant"
        confidence = prediction * 100
    else:
        predicted_class = "Benign"
        confidence = (1 - prediction) * 100

    # Display result
    st.subheader("Prediction")

    if predicted_class == "Malignant":
        st.error(f"Prediction: {predicted_class}")
    else:
        st.success(f"Prediction: {predicted_class}")

    st.write(f"Confidence: {confidence:.2f}%")

