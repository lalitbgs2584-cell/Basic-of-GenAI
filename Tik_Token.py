import tiktoken

# Load tokenizer for a model
encoding = tiktoken.encoding_for_model("gpt-4o-mini")

text = "Hello, how are you?"
decode = [13225, 11, 1495, 553, 481, 30]


# Convert text to tokens
tokens = encoding.encode(text)
new_text = encoding.decode(decode)
print(tokens)
print(new_text)
