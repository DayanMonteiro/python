name = input("Digite o nome do filme:\n")
yearRelease = int(input("Digite o ano de lançamento do filme:\n"))
rating = float(input("Digite a nota do filme:\n"))

# Checks whether the movie is recommended
if rating >= 8.0 and yearRelease >= 2015:
    print(f"O filme {name} é muito bom. Recomendo assistí-lo!")
else:
    print(f"O filme {name} ainda não atingiu a nota necessária.")
    