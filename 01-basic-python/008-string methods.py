movieName = "Matrix Reloaded"

movieDescription = """
A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.
A movie that blends action and philosophy, exploring the nature of reality and human perception.
The person Neo, played by Keanu Reeves, discovers that the world he lives in is a simulated reality created by sentient machines to subdue the human population.
The movie is known for its innovative visual effects, including the use of "bullet time" slow-motion photography, and its complex narrative structure that challenges viewers to question their understanding of reality.
The Matrix is a groundbreaking science fiction film that has had a significant impact on popular culture, inspiring numerous sequels, video games, and other media. It raises philosophical questions about the nature of reality, free will
"""

print(movieName.upper())  # Output: MATRIX
print(movieName.lower())  # Output: matrix
print(movieName.capitalize())  # Output: Matrix
print(movieName.title())  # Output: Matrix
print(movieName.center(10, "-"))  # Output: ********Matrix Reloaded********
print(movieName.find("x"))  # Output: 2 
print(movieName.find("d")) # Output: 7
print(movieName.replace("Reloaded", "Revolutions"))  # Output: Matrix Revolutions
print(movieName.split(","))  # Output: ['Matrix', 'Reloaded']

