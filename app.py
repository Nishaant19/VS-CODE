import streamlit as st
import ollama  # type: ignore
from PIL import Image
import tempfile
from pathlib import Path

st.set_page_config(page_title="Image Describer", layout="centered")
st.title("Image Describer")
st.write("Upload an image and get a description using a local Ollama vision model.")

model = st.selectbox("Choose model", ["llava", "llava:7b", "llava:13b"], index=0)

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg", "webp"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded image", use_container_width=True)

    if st.button("Describe image"):
        with st.spinner("Thinking..."):
            # Save uploaded image to a temporary file because Ollama expects a file path
            suffix = Path(uploaded_file.name).suffix or ".png"
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(uploaded_file.getvalue())
                tmp_path = tmp.name

            try:
                response = ollama.chat(
                    model=model,
                    messages=[
                        {
                            "role": "user",
                            "content": "Describe this image in simple words.",
                            "images": [tmp_path],
                        }
                    ],
                )
                st.subheader("Description")
                st.write(response["message"]["content"])
            except Exception as e:
                st.error(f"Error: {e}")
else:
    st.info("Upload an image to begin.")

st.divider()
st.caption("Install: pip install streamlit ollama pillow")
st.caption("Run: streamlit run app.py")
