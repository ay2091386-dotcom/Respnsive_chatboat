import pandas as pd
import os
import csv
import argparse
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- Auto-generate dataset if not exists ----------
if not os.path.exists("movies.csv"):
    rows = [
        ["title", "genre", "description"],
        ["The Matrix", "Sci-Fi", "A computer hacker learns about the true nature of reality."],
        ["Inception", "Sci-Fi", "A thief who steals corporate secrets through dream-sharing technology."],
        ["Interstellar", "Sci-Fi", "Explorers travel through a wormhole in space to ensure humanity's survival."],
        ["The Dark Knight", "Action", "When the menace known as the Joker wreaks havoc, Batman must save Gotham."],
        ["Titanic", "Romance", "A love story that blossoms on the ill-fated RMS Titanic."],
        ["La La Land", "Romance", "A jazz pianist falls in love with an aspiring actress in Los Angeles."],
        ["Avengers: Endgame", "Action", "The Avengers assemble once more to reverse Thanos's actions and restore balance."],
        ["Iron Man", "Action", "A billionaire builds a suit of armor to fight evil after a life-changing incident."],
        ["Doctor Strange", "Sci-Fi", "A surgeon learns mystical arts to protect the world from magical threats."],
        ["Guardians of the Galaxy", "Sci-Fi", "A group of intergalactic criminals bands together to save the galaxy."],
        ["Black Panther", "Action", "The king of Wakanda must defend his throne from a powerful challenger."],
        ["Shutter Island", "Thriller", "A U.S. Marshal investigates a psychiatric facility on a remote island."],
        ["The Prestige", "Drama", "Two magicians engage in a bitter rivalry to create the best illusion."],
        ["Memento", "Thriller", "A man with short-term memory loss tries to find his wife's killer."],
        ["The Shawshank Redemption", "Drama", "Two imprisoned men form a friendship while enduring life in prison."],
        ["Forrest Gump", "Drama", "A man with a low IQ recounts his extraordinary life journey."],
        ["The Godfather", "Crime", "The aging patriarch of a crime family transfers control to his son."],
        ["The Godfather Part II", "Crime", "The early life of Vito Corleone and his son's reign as Godfather."],
        ["Pulp Fiction", "Crime", "The lives of two hitmen intertwine with other tales of crime."],
        ["The Wolf of Wall Street", "Comedy", "The rise and fall of a wealthy stockbroker involved in corruption."],
        ["The Social Network", "Drama", "The story of Facebook's creation and its founder's legal battles."],
        ["Whiplash", "Drama", "A young drummer is pushed to his limits by an intense instructor."]
    ]
    with open("movies.csv", "w", newline="") as f:
        writer = csv.writer(f, quoting=csv.QUOTE_ALL)
        writer.writerows(rows)
    print("movies.csv created with large dataset!")

# ---------- Load dataset ----------
movies = pd.read_csv("movies.csv")
movies['combined_features'] = movies['genre'] + " " + movies['description']

# ---------- TF-IDF & Cosine Similarity ----------
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(movies['combined_features'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# ---------- Recommendation Function ----------
def recommend_movie(movie_title, num_recommendations=5):
    if movie_title not in movies['title'].values:
        return f"Movie '{movie_title}' not found in the database."

    idx = movies.index[movies['title'] == movie_title][0]
    similarity_scores = list(enumerate(cosine_sim[idx]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    recommendations = [movies.iloc[i]['title'] for i, _ in similarity_scores[1:num_recommendations+1]]
    return recommendations

# ---------- CLI Argument Parser ----------
parser = argparse.ArgumentParser(
    description="🎬 Simple Movie Recommendation System (Content-Based Filtering)",
    epilog="Example: python recommend.py --movie 'Inception' --top 5"
)
parser.add_argument("--movie", type=str, help="Movie title to get recommendations for")
parser.add_argument("--top", type=int, default=5, help="Number of recommendations to display")
parser.add_argument("--list", action="store_true", help="List all available movies in the database")
args = parser.parse_args()

# ---------- Main Execution ----------
if args.list:
    print("\n🎥 Available Movies:\n")
    for title in movies['title']:
        print("-", title)
    print("\nUse: python recommend.py --movie '<movie name>' to get recommendations.")
elif args.movie:
    results = recommend_movie(args.movie, args.top)
    print(f"\nRecommendations for '{args.movie}': {results}")
else:
    movie_input = input("Enter a movie title: ")
    results = recommend_movie(movie_input, args.top)
    print(f"\nRecommendations: {results}")

