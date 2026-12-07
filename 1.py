def max_movies_to_watch(movies: list) -> tuple:
    natija = []
    movies.sort()
    for index, kino in enumerate(movies[:-1]):
        new = [kino]
        for film in movies[index+1:]:
            if new[-1][1] <= film[0]:
                new.append(film)
        if len(new) > len(natija):
            natija = new.copy()
    return len(natija),natija

movies = [(1, 4), (3, 5), (0, 6), (5, 7), (8, 9), (5, 9)] 
print(max_movies_to_watch(movies))
