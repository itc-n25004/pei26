
# replace
char = "what is your name?"
result = char.replace("name", "title")
print(result)
char = "aaaaaaaaaaaaaaaaa"
result = char.replace("a", "b", 5)
print(result)

# startwith
char = "my name is n25004"
result = char.startswith("n25004")
print(result)

result = char.startswith("n25004", 11)
print(result)
