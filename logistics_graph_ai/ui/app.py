import streamlit as st
import pandas as pd
from queries.graph_queries import GraphQueries

st.title("🚚 Logistics Dashboard")

queries = GraphQueries()

option = st.selectbox(
    "Select Data to View",
    ["Loaders", "Packers", "Shipments"]
)

if option == "Loaders":
    data = queries.get_loaders()

elif option == "Packers":
    data = queries.get_packers()

elif option == "Shipments":
    data = queries.get_shipments()

# Convert to DataFrame
df = pd.DataFrame([dict(r) for r in data])

st.dataframe(df)