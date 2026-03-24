import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
movies = pd.read_csv('data/movies.csv')
ratings = pd.read_csv('data/ratings.csv')

# Merge datasets
data = pd.merge(ratings, movies, on='movieId')

# Create user-item matrix
movie_matrix = data.pivot_table(index='userId', columns='title', values='rating')

# Fill missing values
movie_matrix = movie_matrix.fillna(0)

# Compute similarity
similarity = cosine_similarity(movie_matrix.T)

# Get movie titles
movie_titles = movie_matrix.columns

# Recommendation function
def recommend(movie_name):
    if movie_name not in movie_titles:
        return ["Movie not found"]

    index = list(movie_titles).index(movie_name)
    scores = list(enumerate(similarity[index]))

    sorted_movies = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []
    for i in sorted_movies[1:6]:
        recommendations.append(movie_titles[i[0]])

    return recommendations


# Test
if __name__ == "__main__":
    print(recommend("Toy Story (1995)"))