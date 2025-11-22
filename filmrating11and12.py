import json
import os
import numpy as np
import matplotlib.pyplot as plt

app_name="Фильмдер рейтингі базасы"
VERSION=(1, 2)
FILENAME="movies.json"

class Movie:
    """Негізгі фильм класы"""
    def __init__(self, title, year, rating, genres):
        self.title = title
        self.year = year
        self.rating = rating
        self.genres = genres

    def show_info(self):
        print(f"{self.title} ({self.year}) | Рейтинг: {self.rating} | Жанрлар: {', '.join(self.genres)}")

    def to_dict(self):
        return {"type": "Movie", "title": self.title, "year": self.year,
                "rating": self.rating, "genres": self.genres}


class AnimatedMovie(Movie):
    """Туынды класс: мультфильмдер"""
    def __init__(self, title, year, rating, genres, studio):
        super().__init__(title, year, rating, genres)
        self.studio = studio

    def show_info(self):
        print(f"{self.title} ({self.year}) | Рейтинг: {self.rating} | Жанрлар: {', '.join(self.genres)} | Студия: {self.studio}")

    def to_dict(self):
        data=super().to_dict()
        data["type"]="AnimatedMovie"
        data["studio"]=self.studio
        return data

def save_to_file(movies):
    data = {title: movie.to_dict() for title, movie in movies.items()}
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print("Мәліметтер файлға сақталды.")


def load_from_file():
    if not os.path.exists(FILENAME):
        return {}
    with open(FILENAME, "r", encoding="utf-8") as f:
        data = json.load(f)
    movies = {}
    for title, info in data.items():
        if info["type"]=="Movie":
            movies[title]=Movie(info["title"], info["year"], info["rating"], info["genres"])
        elif info["type"]=="AnimatedMovie":
            movies[title]=AnimatedMovie(info["title"], info["year"], info["rating"], info["genres"], info.get("studio", ""))
    return movies

# 12-апта
def plot_ratings(movies):
    if not movies:
        print("База бос, график сала алмаймыз.")
        return

    titles = [movie.title for movie in movies.values()]
    ratings = np.array([movie.rating for movie in movies.values()])

    plt.figure(figsize=(10, 5))
    plt.bar(titles, ratings, color='skyblue')
    plt.ylim(0, 10)
    plt.xlabel("Фильмдер")
    plt.ylabel("Рейтинг")
    plt.title("Фильмдердің рейтингі")
    plt.xticks(rotation=45, ha="right")
    plt.show()
def recursive_countdown(n):
    if n==0:
        print("Санау аяқталды!\n")
        return
    print(n)
    recursive_countdown(n - 1)


def list_movies(movies):
    if not movies:
        print("База бос.")
        return
    print("\n🎬 Барлық фильмдер:")
    for movie in movies.values():
        movie.show_info()


def add_movie(movies):
    title=input("Фильм атауы: ")
    year=input("Жылы: ")
    rating=float(input("Рейтинг: "))
    genres=input("Жанрлар (үтір арқылы бөлінген): ").split(",")

    is_animated=input("Мультфильм бе? (иә/жоқ): ").strip().lower() == "иә"
    if is_animated:
        studio=input("Студия: ")
        movie=AnimatedMovie(title, year, rating, genres, studio)
    else:
        movie=Movie(title, year, rating, genres)

    movies[title]=movie
    print(f"{title} базаға қосылды!")


def delete_movie(movies):
    title = input("Жою үшін фильм атауы: ")
    if title in movies:
        del movies[title]
        print(f"{title} базадан өшірілді.")
    else:
        print("Мұндай фильм табылмады.")


def search_movie(movies):
    query = input("Іздеу үшін атауы немесе жанры: ").lower()
    found = [m for m in movies.values() if query in m.title.lower() or query in ','.join(m.genres).lower()]
    if found:
        print("\n🔍 Іздеу нәтижесі:")
        for m in found:
            m.show_info()
    else:
        print("Фильм табылмады.")

def menu():
    movies = load_from_file()
    while True:
        print(f"\n--- {app_name} v{VERSION[0]}.{VERSION[1]} ---")
        print("1. Фильм қосу")
        print("2. Барлық фильмдер")
        print("3. Іздеу")
        print("4. Жою")
        print("5. Файлға сақтау")
        print("6. Рекурсия мысалы (кері санау)")
        print("7. Шығу")
        print("8. Рейтинг графигін шығару")
        choice = input("Таңдауыңыз (1-8): ").strip()

        if choice == "1":
            add_movie(movies)
        elif choice == "2":
            list_movies(movies)
        elif choice == "3":
            search_movie(movies)
        elif choice == "4":
            delete_movie(movies)
        elif choice == "5":
            save_to_file(movies)
        elif choice == "6":
            n = int(input("Кері санауды бастау саны: "))
            recursive_countdown(n)
        elif choice == "7":
            save_to_file(movies)
            print("Шығу алдында мәліметтер сақталды.")
            recursive_countdown(3)
            break
        elif choice == "8":
            plot_ratings(movies)
        else:
            print("Қате таңдау! 1–8 аралығында таңдаңыз.")


if __name__ == "__main__":
    menu()