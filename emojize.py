import emoji

get_input = input("input: ")

output = emoji.emojize(get_input, language="alias")

print(f"output: {output}")