# Importeer de HTML-generatorfunctie uit je modules
from modules.functies import html_generator
import os

# Definieer de paden naar de mappen met inhoud
pages = "content/pages"
posts = "content/posts"

def main():
    # Genereer HTML voor alle pagina's
    print("Pagina's worden gegenereerd...")
    html_generator(pages)

    # Genereer HTML voor alle blogposts
    print("Blogposts worden gegenereerd...")
    html_generator(posts)

    print("Alle HTML-bestanden zijn succesvol gegenereerd en opgeslagen in de map '_site/'")

# Startpunt van het script
if __name__ == "__main__":
    main()