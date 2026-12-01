movieName1 = "Matrix"
movieName2 = "matrix"

print(movieName1 == movieName2)  # False, because of case sensitivity

movieDescription = """
A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.
A movie that blends action and philosophy, exploring the nature of reality and human perception.
The person Neo, played by Keanu Reeves, discovers that the world he lives in is a simulated reality created by sentient machines to subdue the human population.
The movie is known for its innovative visual effects, including the use of "bullet time" slow-motion photography, and its complex narrative structure that challenges viewers to question their understanding of reality.
The Matrix is a groundbreaking science fiction film that has had a significant impact on popular culture, inspiring numerous sequels, video games, and other media. It raises philosophical questions about the nature of reality, free will
"""
print("movieDescription: '", movieDescription, "'")
# Multiplication of a string
line = "="
print(line * 50)
print("movieDescription: '", movieDescription.strip(), "'")

# Searching for a substring
searchTerm = "Neo"
if searchTerm in movieDescription:
    print(f"The term '{searchTerm}' was found in the movie description.")

