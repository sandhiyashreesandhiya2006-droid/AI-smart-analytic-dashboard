import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE SETTINGS
st.set_page_config(
    page_title="AI Smart Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# TITLE
st.title("🚀 AI Smart Analytics Dashboard")
st.markdown("### Professional Business Intelligence Dashboard")

# SIDEBAR
st.sidebar.title("📌 Dashboard Controls")

# FILE UPLOAD
uploaded_file = st.sidebar.file_uploader(
    "📂 Upload CSV File",
    type=["csv"]
)

# LOAD DATA
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    try:
        df = pd.read_csv("customer_orders_1500.csv")
    except:
        st.warning("⚠️ Upload a CSV file to continue")
        st.stop()

# DATASET INFO
st.sidebar.markdown("---")
st.sidebar.write(f"Rows: {df.shape[0]}")
st.sidebar.write(f"Columns: {df.shape[1]}")

# MENU
option = st.sidebar.selectbox(
    "Select Dashboard Section",
    [
        "Overview",
        "Sales Analysis",
        "Region Analysis",
        "Category Analysis"
    ]
)

# SEARCH FILTER
if "Customer Name" in df.columns:
    search = st.sidebar.text_input("🔍 Search Customer Name")

    if search:
        df = df[
            df["Customer Name"]
            .astype(str)
            .str.contains(search, case=False)
        ]

# REGION FILTER
if "Region" in df.columns:

    region = st.sidebar.selectbox(
        "🌍 Select Region",
        ["All"] + list(df["Region"].dropna().unique())
    )

    if region != "All":
        df = df[df["Region"] == region]

# CATEGORY FILTER
if "Category" in df.columns:

    category = st.sidebar.selectbox(
        "🛒 Select Category",
        ["All"] + list(df["Category"].dropna().unique())
    )

    if category != "All":
        df = df[df["Category"] == category]

# KPI CARDS
numeric_cols = df.select_dtypes(include="number").columns

if len(numeric_cols) > 0:

    first_col = numeric_cols[0]

    total_value = df[first_col].sum()
    avg_value = df[first_col].mean()
    max_value = df[first_col].max()
    rows = len(df)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📊 Total", f"{total_value:,.2f}")
    col2.metric("📈 Average", f"{avg_value:,.2f}")
    col3.metric("🔥 Maximum", f"{max_value:,.2f}")
    col4.metric("📦 Rows", rows)

st.markdown("---")

# OVERVIEW
if option == "Overview":

    st.subheader("📋 Dataset Preview")
    st.dataframe(df)

    st.markdown("---")

    st.subheader("📊 Dataset Information")

    st.write("Total Rows :", df.shape[0])
    st.write("Total Columns :", df.shape[1])

    st.markdown("---")

    st.subheader("🧾 Column Names")

    st.write(list(df.columns))

# SALES ANALYSIS
elif option == "Sales Analysis":

    if len(numeric_cols) > 0:

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        st.subheader("📈 Line Chart")

        fig_line = px.line(
            df,
            y=selected_col,
            title=f"{selected_col} Trend"
        )

        st.plotly_chart(
            fig_line,
            use_container_width=True
        )

        st.subheader("📊 Histogram")

        fig_hist = px.histogram(
            df,
            x=selected_col,
            nbins=20,
            title=f"{selected_col} Distribution"
        )

        st.plotly_chart(
            fig_hist,
            use_container_width=True
        )

# REGION ANALYSIS
elif option == "Region Analysis":

    if "Region" in df.columns and len(numeric_cols) > 0:

        selected_col = numeric_cols[0]

        region_sales = (
            df.groupby("Region")[selected_col]
            .sum()
            .reset_index()
        )

        fig_region = px.bar(
            region_sales,
            x="Region",
            y=selected_col,
            title="Region Analysis"
        )

        st.plotly_chart(
            fig_region,
            use_container_width=True
        )

# CATEGORY ANALYSIS
elif option == "Category Analysis":

    if "Category" in df.columns and len(numeric_cols) > 0:

        selected_col = numeric_cols[0]

        category_sales = (
            df.groupby("Category")[selected_col]
            .sum()
            .reset_index()
        )

        fig_bar = px.bar(
            category_sales,
            x="Category",
            y=selected_col,
            title="Category Analysis"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

        fig_pie = px.pie(
            category_sales,
            names="Category",
            values=selected_col,
            title="Category Distribution"
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

# TOP VALUES
if len(numeric_cols) > 0:

    st.markdown("---")

    selected_col = numeric_cols[0]

    st.subheader("🏆 Top 10 Records")

    top_records = df.nlargest(
        min(10, len(df)),
        selected_col
    )

    st.dataframe(top_records)

# AI INSIGHTS
if len(numeric_cols) > 0:

    st.markdown("---")

    selected_col = numeric_cols[0]

    st.subheader("🤖 AI Insights")

    st.success(
        f"Average {selected_col}: {df[selected_col].mean():,.2f}"
    )

    st.success(
        f"Maximum {selected_col}: {df[selected_col].max():,.2f}"
    )

    st.success(
        f"Minimum {selected_col}: {df[selected_col].min():,.2f}"
    )

# PREDICTION
if len(numeric_cols) > 0:

    st.markdown("---")

    st.subheader("🔮 Future Prediction")

    selected_col = numeric_cols[0]

    future_input = st.slider(
        "Select Growth Percentage",
        1,
        100,
        10
    )

    prediction = (
        df[selected_col].mean()
        * (1 + future_input / 100)
    )

    st.success(
        f"Predicted Value: {prediction:,.2f}"
    )

# DOWNLOAD BUTTON
st.markdown("---")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Dataset",
    data=csv,
    file_name="analytics_data.csv",
    mime="text/csv"
)

# FOOTER
st.markdown("---")
st.caption("✨ Developed using Python, Streamlit & Plotly")


