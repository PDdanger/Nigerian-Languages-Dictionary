from dictionaries.hausa import hausa
from dictionaries.yoruba import yoruba
from dictionaries.igbo import igbo
from dictionaries.berom import berom
from dictionaries.tarok import tarok

languages = {
    "1": ("Hausa", hausa),
    "2": ("Yoruba", yoruba),
    "3": ("Igbo", igbo),
    "4": ("Berom", berom),
    "5": ("Tarok", tarok),
}

print("================================")
print("   NIGERIAN LANGUAGES DICTIONARY")
print("================================")
print("\nSelect a language:")
for number, (name, _) in languages.items():
    print(f"{number}. {name}")

choice = input("\nEnter your choice (1-5): ").strip()

if choice not in languages:
    print("Invalid choice. Please run the program again and select 1 to 5.")
else:
    language, dictionary = languages[choice]
    print(f"Selected language: {language}")
    word = input("Enter an English word: ").strip().lower()
    translation = dictionary.get(word)

    if translation:
        print(f"{word.title()} in {language} is: {translation}")
    else:
        print(f"'{word}' has no verified translation in the {language} dictionary yet.")
