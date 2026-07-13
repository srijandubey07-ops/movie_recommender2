# CineMatch — Movie & Web Series Recommendation System

A mini project (AI/ML, Python) implementing a combined movie + web series
recommender with a Flask backend and an interactive web frontend. Built for
a B.Tech CSE mini project submission.

## Techniques implemented

| Technique | File | Idea |
|---|---|---|
| **Content-Based Filtering** | `recommender.py` → `recommend_content_based` | Represents each title's genres as a TF-IDF vector and ranks other titles by cosine similarity to the selected one. |
| **Collaborative Filtering** | `recommender.py` → `recommend_collaborative` | Item-based CF: builds a user–item rating matrix, computes cosine similarity between titles based on how users rated them, then scores unseen titles as a similarity-weighted average of the user's past ratings. |
| **Matrix Factorization** | `recommender.py` → `recommend_svd` | Uses Truncated SVD to factor the user–item matrix into latent "taste factor" matrices, reconstructs predicted ratings, and recommends the highest predicted, not-yet-rated titles. |

All three techniques work across a combined catalog of **movies and web
series** (each title carries a `type` field), and every recommend endpoint
accepts an optional `type` filter (`all` / `movie` / `series`) so results can
be narrowed to just films or just series.

## Project structure

```
movie_recommender/
├── app.py               # Flask app + REST API routes
├── recommender.py        # All three recommendation engines
├── generate_data.py       # Builds the synthetic MovieLens-style dataset
├── data/
│   ├── movies.csv        # 50 movies + 16 web series, each tagged with a type
│   ├── users.csv          # 200 users (Srijan + friends, then generated names)
│   └── ratings.csv        # ~3,300 simulated ratings from 200 users
├── templates/
│   └── index.html         # Frontend page
├── static/
│   ├── style.css           # Cinema-themed styling
│   └── script.js            # Frontend logic (fetch calls to the API)
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt
python generate_data.py     # (already generated once, re-run to regenerate)
python app.py
```

Then open **http://localhost:5000** in your browser.

## API endpoints

- `GET /api/movies?type=<all|movie|series>` — list of all titles, optionally filtered by type
- `GET /api/users` — list of all users (`userId` + `name`)
- `GET /api/user/<id>/ratings` — a user's rating history
- `GET /api/recommend/content?title=<title>&type=<all|movie|series>` — content-based recs
- `GET /api/recommend/collaborative?user_id=<id>&type=<all|movie|series>` — collaborative filtering recs
- `GET /api/recommend/svd?user_id=<id>&type=<all|movie|series>` — matrix factorization recs

## Dataset note

Real MovieLens data requires an internet download, so this project ships
with a self-contained, synthetically generated dataset: 50 well-known
movies plus 16 popular web series (Game of Thrones, Breaking Bad, The Boys,
Mirzapur, Stranger Things, Money Heist, and more), and 200 simulated user
profiles with genre-biased rating patterns. The first five users are fixed,
named profiles (Srijan, Shivam, Tripti, Sudhanshu, Sarthak) — Srijan's
profile is seeded with 5-star ratings for Game of Thrones, Breaking Bad,
The Boys, Fight Club and Mirzapur, exactly as requested. You can swap in
real MovieLens/TMDB CSVs by replacing the files in `data/` — just keep the
same column names (`movieId, title, genres, type` / `userId, movieId, rating`).

## For your presentation

A matching PowerPoint deck (`CineMatch_Presentation.pptx`) is included,
covering: problem statement, techniques, system architecture, tech stack,
demo screenshots, results/evaluation and future scope.
