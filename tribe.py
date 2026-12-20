import streamlit as st
import pandas as pd

st.title("📚 Study Tribe Finder")

data = {
    'study_hours': [7, 8, 6, 7, 4, 3, 4, 5, 1, 1, 2, 0],
    'phone_hours': [1, 2, 1, 2, 4, 5, 3, 4, 8, 9, 7, 10]
}
df = pd.DataFrame(data)

st.dataframe(df)


from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import plotly.express as px

model = KMeans(n_clusters=3, random_state=42, n_init=10)
df['group'] = model.fit_predict(df)

score = silhouette_score(df[['study_hours', 'phone_hours']], df['group'])
st.write("Silhouette Score:", round(score, 2))
st.dataframe(df)

# Name each group by its center

centers = pd.DataFrame(model.cluster_centers_, columns=['study_hours', 'phone_hours'])
centers['score'] = centers['study_hours'] - centers['phone_hours']
order = centers.sort_values('score').index.tolist()

names = {
    order[0]: 'Phone Addicts',
    order[1]: 'Balanced',
    order[2]: 'Bookworms'
}
df['tribe'] = df['group'].map(names)

fig = px.scatter(
    df,
    x='phone_hours',
    y='study_hours',
    color='tribe',
    color_discrete_map={
        'Bookworms': 'green',
        'Balanced': 'blue',
        'Phone Addicts': 'red'
    },
    title='Study Tribe Finder'
)
st.plotly_chart(fig)
st.dataframe(df)

st.subheader("Find Your Tribe")

my_study = st.slider("Your study hours per day", 0, 15, 10)
my_phone = st.slider("Your phone hours per day", 0, 20, 15)

if st.button("Find My Tribe"):
    my_group = model.predict([[my_study, my_phone]])[0]
    my_tribe = names[my_group]
    st.success(f"You are in: {my_tribe}")