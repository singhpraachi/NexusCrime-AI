import streamlit as st
from streamlit_folium import st_folium

from utils.preprocessing import load_data
from utils.clustering import run_dbscan
from utils.maps import create_map
from utils.analytics import crime_chart
from sklearn.metrics import silhouette_score
from sklearn.metrics import adjusted_rand_score
from sklearn.cluster import KMeans

st.set_page_config(
    page_title="Crime Hotspot AI",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("⚙️ DBSCAN Controls")

eps = st.sidebar.slider(
    "Epsilon (eps)",
    0.001,
    0.05,
    0.01
)

min_samples = st.sidebar.slider(
    "Minimum Points",
    2,
    20,
    5
)

# TITLE
st.markdown("""
#  Crime Hotspot Intelligence System
### AI-Powered Geospatial Crime Analytics
""")

# LOAD DATA
df = load_data("data/crime_data.csv")

# RUN DBSCAN
df = run_dbscan(
    df,
    eps=eps,
    min_samples=min_samples
)
# ==============================
# CLUSTER EVALUATION METRICS
# ==============================

coords = df[
    ["latitude", "longitude"]
].astype(float).values

labels = df["cluster"]

# REMOVE NOISE FOR SILHOUETTE
filtered_df = df[df["cluster"] != -1]

filtered_coords = filtered_df[
    ["latitude", "longitude"]
].astype(float).values

filtered_labels = filtered_df["cluster"]

# DEFAULT VALUES
sil_score = "Not enough clusters"


# SILHOUETTE SCORE
if len(set(filtered_labels)) > 1:

    sil_score = round(
        silhouette_score(
            filtered_coords,
            filtered_labels
        ),
        4
    )




   
    

# SIDEBAR METRICS
st.sidebar.markdown("---")

st.sidebar.markdown("# 📈 Cluster Evaluation")

st.sidebar.metric(
    "Silhouette Score",
    sil_score
)


# SIDEBAR ANALYTICS + DBSCAN EXPLANATION

st.sidebar.markdown("## 📊 Cluster Analytics")

clusters = sorted(df["cluster"].unique())

for cluster in clusters:

    cluster_df = df[df["cluster"] == cluster]

    # CLUSTER NAME
    if cluster == -1:
        cluster_name = "Noise"
    else:
        cluster_name = f"Cluster {cluster}"

    # CORE POINTS
    core_count = len(
        cluster_df[
            cluster_df["point_type"] == "Core"
        ]
    )

    # BORDER POINTS
    border_count = len(
        cluster_df[
            cluster_df["point_type"] == "Border"
        ]
    )

    # TOTAL POINTS
    total_points = len(cluster_df)

    # SIDEBAR BOX
    st.sidebar.info(f"""
{cluster_name}

Total Points: {total_points}

Core Points: {core_count}

Border Points: {border_count}
""")

# DBSCAN EXPLANATION
st.sidebar.markdown("---")

st.sidebar.markdown("""
# 🧠 DBSCAN Concepts

### 🔴 Core Point
A point with enough nearby neighbors inside epsilon distance.

### 🟡 Border Point
A point near a dense cluster but not dense enough itself.

### ⚪ Noise Point
An isolated outlier not belonging to any cluster.

### 📏 Epsilon (eps)
Neighborhood radius used to search nearby points.

### 🔢 MinPts
Minimum nearby points required to form a cluster.

### 🟣 Large Circles
Represent core points.

### 🔵 Small Circles
Represent border points.

### ⚪ White Points
Represent noise/outliers.
""")



# METRICS
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Crimes",
    len(df)
)

col2.metric(
    "Clusters Found",
    len(df["cluster"].unique()) - 1
)

col3.metric(
    "Noise Points",
    len(df[df["cluster"] == -1])
)

# MAP
st.markdown("## 🌍 Crime Hotspot Map")

crime_map = create_map(df)

# Display map using st_folium
st_folium(crime_map, width=1400, height=700)

# CHART
st.plotly_chart(
    crime_chart(df),
    use_container_width=True
)