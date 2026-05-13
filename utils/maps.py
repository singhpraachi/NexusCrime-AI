import folium
from folium.plugins import HeatMap

def create_map(df):

    center_lat = df["latitude"].mean()
    center_lon = df["longitude"].mean()

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=11,
        tiles="CartoDB dark_matter"
    )

    colors = [
        "red",
        "blue",
        "green",
        "purple",
        "orange",
        "pink",
        "cyan",
        "yellow"
    ]

    # ADD POINTS
    for _, row in df.iterrows():

        cluster = row["cluster"]
        point_type = row["point_type"]

        # NOISE
        if cluster == -1:
            color = "white"
            radius = 4

        else:
            color = colors[cluster % len(colors)]

            # CORE POINTS BIGGER
            if point_type == "Core":
                radius = 10

            # BORDER POINTS SMALLER
            else:
                radius = 5

        folium.CircleMarker(
            location=[
                row["latitude"],
                row["longitude"]
            ],
            radius=radius,
            popup=f"""
            <b>Crime:</b> {row['crime_type']}<br>
            <b>Cluster:</b> {cluster}<br>
            <b>Point Type:</b> {point_type}
            """,
            color=color,
            fill=True,
            fill_opacity=0.8
        ).add_to(m)

    # HEATMAP
    heat_data = df[
        ["latitude", "longitude"]
    ].values.tolist()

    HeatMap(heat_data).add_to(m)

    # LEGEND
    legend_html = """

    <div style="
    position: fixed;
    bottom: 50px;
    left: 50px;
    width: 250px;
    height: auto;
    background-color: black;
    border:2px solid grey;
    z-index:9999;
    font-size:14px;
    color:white;
    padding: 10px;
    ">

    <h4>Cluster Legend</h4>

    <p>
    <span style="color:red;">⬤</span> Cluster 0
    </p>

    <p>
    <span style="color:blue;">⬤</span> Cluster 1
    </p>

    <p>
    <span style="color:green;">⬤</span> Cluster 2
    </p>

    <hr>

    <p>
    <span style="color:white;">⬤</span> Noise
    </p>

    <p>
    Large circles = Core Points
    </p>

    <p>
    Small circles = Border Points
    </p>

    </div>

    """

    m.get_root().html.add_child(
        folium.Element(legend_html)
    )

    return m