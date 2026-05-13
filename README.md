#  Crime Hotspot Intelligence System

An AI-powered geospatial crime analytics dashboard built using **DBSCAN clustering**, interactive maps, and real-time cluster evaluation metrics.

This project detects:
- crime hotspots
- dense criminal activity zones
- anomaly regions
- spatial crime patterns

using density-based unsupervised machine learning.

---

# Project Preview

## Features

1.Interactive geospatial crime map  
2.DBSCAN clustering visualization  
3.Core points / Border points / Noise detection  
4.Real-time parameter tuning  
5.Dynamic epsilon & MinPts adjustment  
6.Heatmap visualization  
7.Cluster analytics sidebar  
8.Silhouette Score evaluation  
9.Adjusted Rand Index comparison  
10.Dark-themed intelligence dashboard  
11.nteractive Folium visualization  
12.Streamlit frontend interface  

---

#  What is DBSCAN?

DBSCAN stands for:

> Density-Based Spatial Clustering of Applications with Noise

It groups together points that are closely packed together while identifying isolated points as anomalies/noise.

Unlike K-Means:
- DBSCAN does NOT require specifying cluster count
- handles arbitrary cluster shapes
- detects outliers naturally
- works well on noisy real-world datasets

---

#  DBSCAN Concepts Used

##  Core Point

A point with at least `MinPts` neighbors inside epsilon radius.

##  Border Point

A point near a dense cluster but not dense enough to become a core point.

##  Noise Point

An isolated point not belonging to any cluster.

##  Epsilon (eps)

Neighborhood search radius.

## MinPts

Minimum nearby points required to form a cluster.

---

#  Tech Stack

| Category | Technology |
|---|---|
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| Clustering Algorithm | DBSCAN |
| Mapping | Folium |
| Spatial Analytics | GeoPandas |
| Visualization | Plotly |
| Data Processing | Pandas / NumPy |

---

# Project Structure

```bash
crime-hotspot-ai/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── crime_data.csv
│   └── original_crime_data.csv
│
├── utils/
│   ├── preprocessing.py
│   ├── clustering.py
│   ├── maps.py
│   └── analytics.py
│
├── clean_data.py
│
└── pages/
    ├── 1_Analytics.py
    ├── 2_Hotspots.py
    └── 3_AI_Insights.py
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/crime-hotspot-ai.git
cd crime-hotspot-ai
```

---

# Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

##  Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Dataset Setup

Place your crime dataset inside:

```bash
data/original_crime_data.csv
```

Then clean and preprocess:

```bash
python clean_data.py
```

This automatically:
- formats columns
- removes invalid rows
- samples data
- creates clean dataset

Output:

```bash
data/crime_data.csv
```

---

#  Running the Application

```bash
streamlit run app.py
```

Open:

```bash
http://localhost:8501
```

---

# Cluster Evaluation Metrics

The dashboard dynamically evaluates clustering quality using:

## silhouette Score

Measures:
- cluster separation
- density quality
- clustering effectiveness

Range:

- closer to **1** → excellent clustering
- near **0** → overlapping clusters
- negative → poor clustering

---
#  Dashboard Features

##  Interactive Map
- cluster visualization
- hotspot detection
- zoomable geospatial interface

## Cluster Analytics
- total points
- core points
- border points
- noise points

## Heatmap Layer
Visual density representation of criminal activity.

## Real-Time Controls
Adjust:
- epsilon
- MinPts

and observe live clustering changes.

---

#  Screenshots

## Main Dashboard

_Add screenshots here_

---
#  Future Improvements

- [ ] Real-time crime streaming
- [ ] Time-series hotspot evolution
- [ ] Predictive crime forecasting
- [ ] 3D cluster visualization
- [ ] AI-generated crime reports
- [ ] HDBSCAN implementation
- [ ] OPTICS clustering comparison
- [ ] Automated epsilon optimization
- [ ] GPT-powered hotspot summaries

---

#  Learning Outcomes

This project demonstrates:

- unsupervised machine learning
- density-based clustering
- geospatial analytics
- interactive dashboard development
- data visualization
- cluster evaluation techniques
- spatial intelligence systems

---

#  Why This Project Matters

Most clustering projects stop at:
- static plots
- basic clustering
- toy datasets

This system focuses on:
- real-world geospatial intelligence
- anomaly detection
- interactive visualization
- explainable clustering
- production-style ML interfaces

---

# Key Skills Demonstrated

- Machine Learning
- DBSCAN Clustering
- Geospatial AI
- Data Visualization
- Streamlit
- Folium
- GeoPandas
- Plotly
- Spatial Analytics
- Interactive Dashboards

---

#  Contributing

Contributions, improvements, and feature suggestions are welcome.

Feel free to fork the project and open pull requests.

---



---

# Author

Built with  using Python, Geospatial AI, and DBSCAN.

---

#  If You Like This Project

Give it a star on GitHub 
