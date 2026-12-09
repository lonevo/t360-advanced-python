favourite_movies = [
    {
        "title": "Django Unchained",
        "year": 2012,
        "rating": 8.5,
        "description": "A freed slave named Django teams up with a German bounty hunter to rescue his wife from a brutal plantation owner in Mississippi.",
        "directors": ["Quentin Tarantino"],
        "writers": ["Quentin Tarantino"],
        "actors": ["Jamie Foxx", "Christoph Waltz", "Leonardo DiCaprio"],
        "genres": ["Drama", "Western"]
    },
    {
        "title": "Interstellar",
        "year": 2014,
        "rating": 8.7,
        "description": "In a future where Earth is becoming uninhabitable, a group of astronauts travels through space in search of a new home for humanity.",
        "directors": ["Christopher Nolan"],
        "writers": ["Jonathan Nolan", "Christopher Nolan"],
        "actors": ["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain"],
        "genres": ["Adventure", "Drama", "Sci-Fi"]
    },
    {
        "title": "The Green Mile",
        "year": 1999,
        "rating": 8.6,
        "description": "A death row prison guard encounters a gentle giant with mysterious supernatural abilities, changing the lives of everyone around him.",
        "directors": ["Frank Darabont"],
        "writers": ["Stephen King", "Frank Darabont"],
        "actors": ["Tom Hanks", "Michael Clarke Duncan", "David Morse"],
        "genres": ["Crime", "Drama", "Fantasy"]
    },
    {
        "title": "The Shawshank Redemption",
        "year": 1994,
        "rating": 9.3,
        "description": "After being wrongfully convicted of murder, banker Andy Dufresne is sentenced to life in prison, where he develops an unlikely friendship and never gives up hope.",
        "directors": ["Frank Darabont"],
        "writers": ["Stephen King", "Frank Darabont"],
        "actors": ["Tim Robbins", "Morgan Freeman", "Bob Gunton"],
        "genres": ["Crime", "Drama"]
    }
]

#Task1

print("Title of the first movie is: "+favourite_movies[0]["title"])
print("The release of the second movie is: " + str(favourite_movies[1]["year"]))
print("The IMDb rating of the third movie is: " + str(favourite_movies[2]["rating"]))
print("The short description of the fourth movie is: " + favourite_movies[3]["description"])

print("The lead director of the first movie is: " + str(favourite_movies[0]["directors"][0]))
print("The lead writer of the second movie is: " + str(favourite_movies[1]["writers"][0]))
print("The lead star of the third movie is: " + str(favourite_movies[2]["actors"][0]))
print("The main genre of the fourth movie is: " + str(favourite_movies[3]["genres"][0]))

sum = 0
age = 0

for item in favourite_movies:
    sum += float(item["rating"])
    age += int(item["year"])

print("Az IMDb pontok átlaga: "+str(sum/4))
print("A filmek átlag életkora: " + str(2026-(age/4)))