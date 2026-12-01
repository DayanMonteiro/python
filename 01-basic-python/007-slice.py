movieName = "O senhor dos anéis: A sociedade do anel"

# string [start:end:step] - indices are zero-based, and the end index is exclusive

# search for the first characters of the primary position
print(movieName[0:])  # Output: O s


# searching for a string up to the last line
print(movieName[:7])  

# searches for the entire string from the third line to the last line
print(movieName[2:])  # Output: senhor dos anéis: A sociedade do anel

"""
string[start:end:step]
The index begins at position 0 | end index - 1
step - determines the increment. By default, this number is 1

"""

# Search the entire string, two characters at a time
print(movieName[::2])  # Output: Osehrdsae:  sccid o n

# Search for the entire string at odd-numbered indices
print(movieName[1::2])  # Output: nhodae: A ociad o a

# Reverse the string from back to front
print(movieName[::-1])  # Output: len a edaicos A :séinla sod rohsne O