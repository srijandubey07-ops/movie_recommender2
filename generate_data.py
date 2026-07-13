"""
Generates a small MovieLens-style dataset (movies.csv + ratings.csv)
so the recommender system has real data to work with.
"""
import csv
import random

random.seed(42)

MOVIES = [
    (1, "The Shawshank Redemption", "Drama", "Movie"),
    (2, "The Godfather", "Crime|Drama", "Movie"),
    (3, "The Dark Knight", "Action|Crime|Drama", "Movie"),
    (4, "Pulp Fiction", "Crime|Drama", "Movie"),
    (5, "Forrest Gump", "Drama|Romance", "Movie"),
    (6, "Inception", "Action|Sci-Fi|Thriller", "Movie"),
    (7, "The Matrix", "Action|Sci-Fi", "Movie"),
    (8, "Interstellar", "Adventure|Drama|Sci-Fi", "Movie"),
    (9, "Fight Club", "Drama|Thriller", "Movie"),
    (10, "Goodfellas", "Crime|Drama", "Movie"),
    (11, "The Lord of the Rings: The Fellowship of the Ring", "Adventure|Fantasy", "Movie"),
    (12, "Se7en", "Crime|Thriller", "Movie"),
    (13, "The Silence of the Lambs", "Crime|Thriller", "Movie"),
    (14, "Saving Private Ryan", "Drama|War", "Movie"),
    (15, "The Green Mile", "Crime|Drama|Fantasy", "Movie"),
    (16, "Gladiator", "Action|Adventure|Drama", "Movie"),
    (17, "The Prestige", "Drama|Mystery|Sci-Fi", "Movie"),
    (18, "The Departed", "Crime|Drama|Thriller", "Movie"),
    (19, "Whiplash", "Drama|Music", "Movie"),
    (20, "The Lion King", "Animation|Adventure|Drama", "Movie"),
    (21, "Toy Story", "Animation|Adventure|Comedy", "Movie"),
    (22, "Finding Nemo", "Animation|Adventure|Comedy", "Movie"),
    (23, "Up", "Animation|Adventure|Comedy", "Movie"),
    (24, "Coco", "Animation|Adventure|Family", "Movie"),
    (25, "Shrek", "Animation|Adventure|Comedy", "Movie"),
    (26, "Avengers: Endgame", "Action|Adventure|Sci-Fi", "Movie"),
    (27, "Iron Man", "Action|Adventure|Sci-Fi", "Movie"),
    (28, "Guardians of the Galaxy", "Action|Adventure|Comedy", "Movie"),
    (29, "Spider-Man: Into the Spider-Verse", "Animation|Action|Adventure", "Movie"),
    (30, "Black Panther", "Action|Adventure|Sci-Fi", "Movie"),
    (31, "Titanic", "Drama|Romance", "Movie"),
    (32, "The Notebook", "Drama|Romance", "Movie"),
    (33, "La La Land", "Comedy|Drama|Music", "Movie"),
    (34, "Pretty Woman", "Comedy|Romance", "Movie"),
    (35, "500 Days of Summer", "Comedy|Drama|Romance", "Movie"),
    (36, "Get Out", "Horror|Mystery|Thriller", "Movie"),
    (37, "A Quiet Place", "Horror|Sci-Fi|Thriller", "Movie"),
    (38, "The Conjuring", "Horror|Mystery|Thriller", "Movie"),
    (39, "It", "Horror|Fantasy", "Movie"),
    (40, "Hereditary", "Horror|Mystery|Drama", "Movie"),
    (41, "3 Idiots", "Comedy|Drama", "Movie"),
    (42, "Dangal", "Action|Biography|Drama", "Movie"),
    (43, "PK", "Comedy|Drama|Sci-Fi", "Movie"),
    (44, "Zindagi Na Milegi Dobara", "Comedy|Drama", "Movie"),
    (45, "Queen", "Comedy|Drama", "Movie"),
    (46, "Dilwale Dulhania Le Jayenge", "Drama|Romance", "Movie"),
    (47, "Andhadhun", "Crime|Thriller|Comedy", "Movie"),
    (48, "Baahubali: The Beginning", "Action|Drama|Fantasy", "Movie"),
    (49, "Taare Zameen Par", "Drama|Family", "Movie"),
    (50, "Lagaan", "Adventure|Drama|Sport", "Movie"),
    # ---- Web series ----
    (51, "Game of Thrones", "Action|Adventure|Drama|Fantasy", "Series"),
    (52, "Breaking Bad", "Crime|Drama|Thriller", "Series"),
    (53, "The Boys", "Action|Comedy|Sci-Fi", "Series"),
    (54, "Mirzapur", "Action|Crime|Drama", "Series"),
    (55, "Stranger Things", "Drama|Fantasy|Horror|Sci-Fi", "Series"),
    (56, "Money Heist", "Action|Crime|Drama", "Series"),
    (57, "The Office", "Comedy", "Series"),
    (58, "Friends", "Comedy|Romance", "Series"),
    (59, "Peaky Blinders", "Crime|Drama", "Series"),
    (60, "Dark", "Drama|Mystery|Sci-Fi", "Series"),
    (61, "Sacred Games", "Action|Crime|Drama", "Series"),
    (62, "The Crown", "Drama|History", "Series"),
    (63, "Narcos", "Biography|Crime|Drama", "Series"),
    (64, "Better Call Saul", "Crime|Drama", "Series"),
    (65, "Chernobyl", "Drama|History|Thriller", "Series"),
    (66, "The Mandalorian", "Action|Adventure|Sci-Fi", "Series"),
]

NUM_USERS = 200
MIN_RATINGS, MAX_RATINGS = 8, 25

# Featured users get fixed IDs 1-5 so they're always easy to find at the
# top of the dropdown. Srijan's favourites are pinned exactly as requested;
# everyone else gets the same randomized, genre-biased rating pattern as
# the rest of the simulated users (just under a real name).
FEATURED_USERS = [
    (1, "Srijan", ["Game of Thrones", "Breaking Bad", "The Boys", "Fight Club", "Mirzapur"]),
    (2, "Shivam", None),
    (3, "Tripti", None),
    (4, "Sudhanshu", None),
    (5, "Sarthak", None),
]
FEATURED_IDS = {u[0] for u in FEATURED_USERS}

FIRST_NAMES = [
    "Aarav", "Ishita", "Rohan", "Priya", "Kabir", "Ananya", "Vikram", "Sneha",
    "Aditya", "Meera", "Arjun", "Kavya", "Rahul", "Diya", "Karan", "Neha",
    "Aryan", "Pooja", "Siddharth", "Riya", "Dev", "Tanya", "Manav", "Simran",
    "Yash", "Aisha", "Nikhil", "Shreya", "Varun", "Kritika",
]
LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Singh", "Kumar", "Mehta", "Joshi", "Reddy",
    "Nair", "Iyer", "Chopra", "Malhotra", "Kapoor", "Bansal", "Agarwal",
]


def generate_users():
    rows = list(FEATURED_USERS_AS_ROWS())
    used_names = {name for _, name, _ in FEATURED_USERS}
    for user_id in range(1, NUM_USERS + 1):
        if user_id in FEATURED_IDS:
            continue
        while True:
            name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
            candidate = f"{name} {user_id}" if name in used_names else name
            if candidate not in used_names:
                used_names.add(candidate)
                break
        rows.append((user_id, candidate))
    rows.sort(key=lambda r: r[0])
    return rows


def FEATURED_USERS_AS_ROWS():
    for user_id, name, _ in FEATURED_USERS:
        yield (user_id, name)


def generate_ratings():
    rows = []
    genre_bias_pool = ["Drama", "Action", "Comedy", "Sci-Fi", "Romance",
                        "Thriller", "Animation", "Horror", "Crime", "Adventure"]
    title_to_movie = {m[1]: m for m in MOVIES}
    featured_favorites = {u[0]: u[2] for u in FEATURED_USERS if u[2]}

    for user_id in range(1, NUM_USERS + 1):
        fav_genres = random.sample(genre_bias_pool, k=random.randint(2, 3))
        n_ratings = random.randint(MIN_RATINGS, MAX_RATINGS)
        movie_pool = list(MOVIES)
        random.shuffle(movie_pool)

        def score(movie):
            genres = movie[2].split("|")
            return sum(1 for g in genres if g in fav_genres)

        movie_pool.sort(key=score, reverse=True)

        pinned_titles = featured_favorites.get(user_id, [])
        pinned_ids = {title_to_movie[t][0] for t in pinned_titles if t in title_to_movie}

        # Pinned favourites always get a top rating first...
        for movie_id in pinned_ids:
            rows.append((user_id, movie_id, 5.0))

        # ...then fill out the rest of this user's ratings from a shuffled
        # pool (excluding anything already pinned), same as every other user.
        remaining_slots = max(0, n_ratings - len(pinned_ids))
        remaining_pool = [m for m in movie_pool if m[0] not in pinned_ids]
        chosen = remaining_pool[:remaining_slots]
        random.shuffle(chosen)

        for movie in chosen:
            base = 3.0 + score(movie) * 0.8
            rating = max(1.0, min(5.0, round(base + random.uniform(-1.2, 1.2) * 2) / 2))
            rows.append((user_id, movie[0], rating))
    return rows


def main():
    with open("data/movies.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["movieId", "title", "genres", "type"])
        writer.writerows(MOVIES)

    users = generate_users()
    with open("data/users.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["userId", "name"])
        writer.writerows(users)

    ratings = generate_ratings()
    with open("data/ratings.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["userId", "movieId", "rating"])
        writer.writerows(ratings)

    n_movies = sum(1 for m in MOVIES if m[3] == "Movie")
    n_series = sum(1 for m in MOVIES if m[3] == "Series")
    print(f"Generated {n_movies} movies + {n_series} web series, {len(users)} named users, and {len(ratings)} ratings.")


if __name__ == "__main__":
    main()
