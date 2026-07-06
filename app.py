from aksharamukha import transliterate

def to_kannada(text):
    return transliterate.process("IAST", "Kannada", text)

print("=== English to Kannada Transliterator ===")
print("Type 'exit' to stop\n")

while True:
    word = input("Enter text: ")

    if word.lower() == "exit":
        print("Goodbye!")
        break

    print("Kannada:", to_kannada(word))
    print()