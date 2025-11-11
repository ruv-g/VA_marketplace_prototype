
import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Virgin Marketplace", layout="wide")

st.title("Virgin Atlantic – Marketplace")

BASE=os.path.dirname(os.path.abspath(__file__))
df=pd.read_csv(os.path.join(BASE,"marketplace_items.csv"))

# Read query param (NEW API ONLY)
material_name = st.query_params.get("material", "")

# Clean sidebar
with st.sidebar:
    cat = st.selectbox("Category", ["All"] + sorted(df["category"].unique()))
    search = st.text_input("Search")

filtered = df.copy()
if cat != "All":
    filtered = filtered[filtered["category"] == cat]
if search:
    filtered = filtered[filtered["material"].str.contains(search, case=False)]

def render_item(item):
    st.header(item["material"])
    img=os.path.join(BASE,"images",item["image_file"])
    if os.path.exists(img):
        st.image(img,use_column_width=True)
    st.subheader("Details")
    st.write("Category:", item["category"])
    st.write("Condition:", item["condition"])
    st.subheader("Actions")
    st.button("Resell")
    st.button("Refurbish")
    st.button("Recycle")

# If linked by QR
if material_name and material_name in df["material"].values:
    it = df[df["material"]==material_name].iloc[0]
    render_item(it)
else:
    st.subheader("Browse Materials")
    items = filtered.to_dict(orient="records")
    for i in range(0,len(items),3):
        cols = st.columns(3)
        for col,it in zip(cols,items[i:i+3]):
            with col:
                st.image(os.path.join(BASE,"images",it["image_file"]), use_column_width=True)
                st.markdown(f"**{it['material']}**")
                if st.button(f"View {it['material']}", key="v_"+it["material"]):
                    st.query_params.update({"material": it["material"]})
                    st.rerun()
