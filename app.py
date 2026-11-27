
import streamlit as st
import easyocr
from PIL import Image
import numpy as np
from textblob import TextBlob

st.set_page_config(
    page_title="Handwritten Text Recognition",
    page_icon="✍️"
)

@st.cache_resource
def load_ocr():
    return easyocr.Reader(["en"], gpu=False)

reader = load_ocr()

st.title("Handwritten Text Recognition")
st.caption("Upload an image with handwritten or printed text. Powered by EasyOCR.")

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)

    with st.spinner("Reading text..."):
        results = reader.readtext(np.array(image))

    if not results:
        st.warning("No text detected. Try a clearer, higher-contrast image.")
    else:
        raw_text = " ".join(text for _, text, _ in results).strip()

        st.subheader("Raw Output")
        st.write(raw_text)

        st.subheader("Corrected Output")
        st.write(str(TextBlob(raw_text).correct()))

        with st.expander("Confidence per detected word/line"):
            for _, text, prob in results:
                st.write(f"{text} — {prob:.0%}")
