import streamlit as st
from google import genai
import os
from dotenv import load_dotenv
from PIL import Image

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

st.title("AI Code Debugger App", anchor=False)
st.header("Upload your code error screenshots & and get the solutions")
st.divider()
images = st.file_uploader(
    "Upload your images here", type=["jpg", "jpeg", "png"], accept_multiple_files=True
)
select = st.selectbox("Choose any type", ("Hints", "Solution with codes"), index=None)
pil_images = []
if images:
    st.subheader("Your uploaded images:")
    cols = st.columns(len(images))
    for i, img in enumerate(images):
        image = Image.open(img)
        pil_images.append(image)
        with cols[i]:
            st.image(image)

press = st.button("Debug code", type="primary")
if press:
    if not images:
        st.error("You must upload images")
    if not select:
        st.error("You must choose a type")

    if images and select:
        with st.spinner("AI is generation your solutions"):
            prompt = f"""
            You are an expert programmer.Analyze the uploaded error screenshots.
            Task: {select}
            If 'Hints': give only guidance.
            If 'Solution with codes': give full corrected code.
            """
            content = pil_images + [prompt]
            response = client.models.generate_content(
                model="gemini-3-flash-preview", contents=[pil_images, content]
            )
            st.write(response.text)
