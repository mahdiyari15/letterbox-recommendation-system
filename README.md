# 🎬 Letterboxd Friendship Recommendation System

A data-science project that scrapes **Letterboxd** users and their movie ratings, stores them in a database, engineers taste features and trains **autoencoder** embeddings to recommend users with similar taste.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Selenium-43B02A?style=flat&logo=selenium&logoColor=white">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat&logo=sqlite&logoColor=white">
  <img src="https://img.shields.io/badge/TensorFlow-FF6F00?style=flat&logo=tensorflow&logoColor=white">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white">
  <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=flat&logo=powerbi&logoColor=black">
</p>

## Phases

| Phase | What was built |
|---|---|
| [Phase 1](Phase%201) | Web scraping of users, movies and ratings with Selenium; exploratory dashboards in Power BI |
| [Phase 2](Phase%202) | SQLite database schema, data loading, preprocessing and feature engineering (favourite genres, rating spread, user "personality"), packaged with Docker |
| [Phase 3](Phase%203) | User and movie **autoencoders** (TensorFlow/Keras) whose latent embeddings drive the friend recommendations; full pipeline run with Papermill |

## Run the final pipeline

```bash
cd "Phase 3/Phase3_Final"
pip install -r ../requirements.txt   # or build the Dockerfile in "Phase 3"
python pipeline.py
```

Reports and the presentation are included in each phase folder.
