from sklearn.cluster import DBSCAN
import numpy as np

def run_dbscan(df, eps, min_samples):

    coords = df[["latitude", "longitude"]].values

    dbscan = DBSCAN(
        eps=eps,
        min_samples=min_samples
    )

    clusters = dbscan.fit_predict(coords)

    df["cluster"] = clusters

    # ALL POINTS DEFAULT TO BORDER
    df["point_type"] = "Border"

    # CORE POINTS
    core_samples_mask = np.zeros_like(
        clusters,
        dtype=bool
    )

    core_samples_mask[
        dbscan.core_sample_indices_
    ] = True

    df.loc[
        core_samples_mask,
        "point_type"
    ] = "Core"

    # NOISE POINTS
    df.loc[
        df["cluster"] == -1,
        "point_type"
    ] = "Noise"

    return df