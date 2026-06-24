import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Streaming Analytics Dashboard",
    page_icon="🎬",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    netflix = pd.read_csv("data/netflix_titles.csv")
    disney = pd.read_csv("data/disney_plus_titles.csv")
    amazon = pd.read_csv("data/amazon_prime_titles.csv")

    netflix["Platform"] = "Netflix"
    disney["Platform"] = "Disney+"
    amazon["Platform"] = "Amazon Prime"

    df = pd.concat(
        [netflix, disney, amazon],
        ignore_index=True
    )

    df["country"] = df["country"].fillna("Unknown")
    df["listed_in"] = df["listed_in"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Unknown")

    return df


df = load_data()

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🎬 Streaming Analytics Dashboard")
st.markdown(
    "📊 Explore trends, genres, ratings, content growth, and platform performance across major streaming services."
)

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("🔍 Filters")

selected_platforms = st.sidebar.multiselect(
    "Platform",
    options=df["Platform"].unique(),
    default=df["Platform"].unique()
)

search_title = st.sidebar.text_input(
    "Search Title"
)

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------

filtered_df = df[
    df["Platform"].isin(selected_platforms)
]

if search_title:

    filtered_df = filtered_df[
        filtered_df["title"].str.contains(
            search_title,
            case=False,
            na=False
        )
    ]

# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Titles", len(filtered_df))

with col2:
    st.metric(
        "Movies",
        len(
            filtered_df[
                filtered_df["type"] == "Movie"
            ]
        )
    )

with col3:
    st.metric(
        "TV Shows",
        len(
            filtered_df[
                filtered_df["type"] == "TV Show"
            ]
        )
    )

with col4:
    st.metric(
        "Countries",
        filtered_df["country"].nunique()
    )

st.divider()

# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📊 Overview",
        "🎭 Genres",
        "🌍 Countries",
        "📋 Raw Data"
    ]
)

# ==================================================
# OVERVIEW
# ==================================================

with tab1:

    st.subheader("Platform Comparison")

    platform_counts = (
        filtered_df["Platform"]
        .value_counts()
        .reset_index()
    )

    platform_counts.columns = [
        "Platform",
        "Count"
    ]

    fig = px.bar(
        platform_counts,
        x="Platform",
        y="Count",
        title="Content by Platform"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Movies vs TV Shows")

    type_counts = (
        filtered_df["type"]
        .value_counts()
        .reset_index()
    )

    type_counts.columns = [
        "Type",
        "Count"
    ]

    fig = px.pie(
        type_counts,
        names="Type",
        values="Count",
        title="Movies vs TV Shows"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Release Year Trend")

    yearly = (
        filtered_df["release_year"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    yearly.columns = [
        "Year",
        "Count"
    ]

    fig = px.line(
        yearly,
        x="Year",
        y="Count",
        markers=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# GENRES
# ==================================================

with tab2:

    st.subheader("Top Genres")

    genres = (
        filtered_df["listed_in"]
        .str.split(",")
        .explode()
        .str.strip()
    )

    top_genres = (
        genres.value_counts()
        .head(10)
        .reset_index()
    )

    top_genres.columns = [
        "Genre",
        "Count"
    ]

    fig = px.bar(
        top_genres,
        x="Count",
        y="Genre",
        orientation="h",
        title="Top 10 Genres"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Ratings Distribution")

    ratings = (
        filtered_df["rating"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    ratings.columns = [
        "Rating",
        "Count"
    ]

    fig = px.bar(
        ratings,
        x="Rating",
        y="Count",
        title="Ratings Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# COUNTRIES
# ==================================================

with tab3:

    st.subheader("Top Countries")

    countries = (
        filtered_df["country"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    countries.columns = [
        "Country",
        "Count"
    ]

    fig = px.bar(
        countries,
        x="Count",
        y="Country",
        orientation="h",
        title="Top Countries"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# RAW DATA
# ==================================================

with tab4:

    st.subheader("Dataset Explorer")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    csv = filtered_df.to_csv(
        index=False
    )

    st.download_button(
        label="📥 Download Dataset",
        data=csv,
        file_name="streaming_report.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Built using Streamlit, Pandas and Plotly"
)