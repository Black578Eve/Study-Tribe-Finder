# Study Tribe Finder

A Streamlit machine learning app that groups students into study tribes based on their daily study hours and phone hours.

## Tribes

- **Bookworms**: High study hours, low phone hours
- **Balanced**: Moderate study and phone hours
- **Phone Addicts**: Low study hours, high phone hours

## Features

- Displays the student dataset
- Uses KMeans clustering to create 3 student groups
- Calculates the Silhouette Score to measure cluster quality
- Visualizes the groups with an interactive Plotly scatter chart
- Lets new students find their tribe using sliders

## Machine Learning Concept

This is an **unsupervised learning** project because the data has no labels. The model finds patterns and groups similar students together.

- **Algorithm**: KMeans Clustering
- **Evaluation Metric**: Silhouette Score
- **Features**: `study_hours`, `phone_hours`

## Tech Stack

- Python
- Streamlit
- Pandas
- Scikit-learn
- Plotly

