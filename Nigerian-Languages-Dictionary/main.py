import tkinter as tk
from tkinter import ttk

from dictionaries.berom import berom
from dictionaries.hausa import hausa
from dictionaries.igbo import igbo
from dictionaries.tarok import tarok
from dictionaries.yoruba import yoruba


LANGUAGES = {
    "Hausa": hausa,
    "Yoruba": yoruba,
    "Igbo": igbo,
    "Berom": berom,
    "Tarok": tarok,
}


def lookup_translation(language: str, word: str) -> str:
    normalized_word = word.strip().casefold()
    dictionary = LANGUAGES[language]

    for english_word, translation in dictionary.items():
        if english_word.casefold() == normalized_word and translation:
            return translation

    return "No verified translation available."


def main() -> None:
    window = tk.Tk()
    window.title("NAIJA TRANSLATION")
    window.geometry("480x280")
    window.minsize(360, 240)

    language_var = tk.StringVar(value="Hausa")
    word_var = tk.StringVar()
    result_var = tk.StringVar(value="Translation will appear here.")

    content = ttk.Frame(window, padding=20)
    content.pack(fill="both", expand=True)

    ttk.Label(content, text="Choose a language:").pack(anchor="w")
    language_menu = ttk.Combobox(
        content,
        textvariable=language_var,
        values=list(LANGUAGES),
        state="readonly",
    )
    language_menu.pack(fill="x", pady=(4, 14))

    ttk.Label(content, text="Enter an English word:").pack(anchor="w")
    word_entry = ttk.Entry(content, textvariable=word_var)
    word_entry.pack(fill="x", pady=(4, 14))

    ttk.Label(content, text="Translation:").pack(anchor="w")
    result_label = ttk.Label(
        content,
        textvariable=result_var,
        anchor="center",
        wraplength=420,
    )
    result_label.pack(fill="x", pady=(4, 14))

    def translate() -> None:
        word = word_var.get().strip()
        if not word:
            result_var.set("Enter an English word to translate.")
            return

        result_var.set(lookup_translation(language_var.get(), word))

    ttk.Button(content, text="Translate", command=translate).pack()
    word_entry.bind("<Return>", lambda _event: translate())
    word_entry.focus()

    window.mainloop()


if __name__ == "__main__":
    main()
