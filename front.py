import streamlit as st
import requests


st.title("EuroSAT Front")
#
# st.text("Download Images")
#
# st.text("Download Images here and model can be predict")
# api_url = "http://127.0.0.1:8000/predict/"
#
uploaded_file = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])
#
if uploaded_file and st.button("Predict"):
    st.image(uploaded_file)
    response = requests.post("http://127.0.0.1:8000/predict", files={"image": uploaded_file})
    # response = response.json()
    if response.ok:
        st.success(f"Ответ:  {response.json()['Answer'].title()}")
    else:
        response = response.json()
        st.error("Something went wrong")
#     for file in uploaded_file:
#         st.image(file)
#
# if st.button("Predict"):
#     for file in uploaded_file:
#
#         files = {"image":file.getvalue()}
#         response = requests.post(api_url, files={"image":file})
#
#         if response.status_code == 200:
#             result = response.json()
#             st.succes(f"Model think this is a:{result['Answer']}")
#
#         else:
#             st.error("API Error")