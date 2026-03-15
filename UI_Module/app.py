import streamlit as st
from PIL import Image
import os

st.set_page_config(page_title="TC Generator", layout="centered")

BASE_DIR = os.path.dirname(__file__)
img_path = os.path.join(BASE_DIR, "static", "profile.png")

# header with profile image on the left
col1, col2 = st.columns([0.15, 0.85])
with col1:
    if os.path.exists(img_path):
        img = Image.open(img_path)
        st.image(img, width=96)  # increase width to change size
    else:
        st.write("")  # or st.info("Add static/profile.png")
with col2:
    st.title("AI Test Case Generator")
    st.subheader("Developed by Vishnu")

st.markdown("---")

# blue paragraph
st.markdown(
    "<p style='color:blue'>Automatically generating test cases based on the COI (Conditions of Interest) defined in the mapped work item by leveraging AI.</p>",
    unsafe_allow_html=True,
)

# input area and submit
workitem = st.text_area("Map your workitem here:", placeholder="Type your prompt here...")
if st.button("Add Workitem"):
    if workitem.strip():
        st.success("Submitted text:")
        st.write(workitem)
    else:
        st.warning("Please enter a workitem before submitting.")