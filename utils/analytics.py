import plotly.express as px
def crime_chart(df):
    fig=px.histogram(
        df,
        x='crime_type',
        title="Distribution of Crime Types",
        labels={"crime_type":"Crime Type"},
        color="crime_type",

    )
    fig.update_layout(
        xaxis_title="Crime Type",
        yaxis_title="Count",
        showlegend=False
    )
    return fig