# Importeer standaardmodules voor bestandsbeheer en Markdown-verwerking
import os
import markdown
import frontmatter

# Importeer Jinja2 voor het laden en renderen van HTML-templates
from jinja2 import Environment, FileSystemLoader

# Deze functie genereert HTML-bestanden op basis van Markdown-bestanden in een opgegeven map
def html_generator(folder_path):
    # Maak een Jinja2-omgeving aan en geef aan waar de templates zich bevinden
    env = Environment(loader=FileSystemLoader("templates"))

    # Laad de template 'base.html' die gebruikt wordt voor alle pagina's
    template = env.get_template("base.html")

    # Definieer de map waarin de gegenereerde HTML-bestanden worden opgeslagen
    output_folder = "_site"

    # Maak de map '_site' aan als die nog niet bestaat
    os.makedirs(output_folder, exist_ok=True)

    # Doorloop alle bestanden in de opgegeven map
    for filename in os.listdir(folder_path):

        # Verwerk alleen bestanden die eindigen op '.md' (Markdown-bestanden)
        if filename.endswith(".md"):
            # Bouw het volledige pad naar het Markdown-bestand
            file_path = os.path.join(folder_path, filename)

            # Laad het bestand en haal de frontmatter en inhoud eruit
            post = frontmatter.load(file_path)

            # Zet de Markdown-inhoud om naar HTML
            html_content = markdown.markdown(post.content)

            # Vul de HTML-template met gegevens uit de frontmatter en de HTML-inhoud
            rendered_html = template.render(
                title=post.get("title", "Geen titel"),      # Titel van de pagina
                author=post.get("author", "Onbekend"),       # Auteur van de pagina
                date=post.get("date", "Onbekend"),           # Datum van publicatie
                content=html_content                         # De HTML-versie van de inhoud
            )

            # Bepaal de naam van het outputbestand door '.md' te vervangen door '.html'
            output_filename = filename.replace(".md", ".html")

            # Bouw het volledige pad naar het outputbestand
            output_path = os.path.join(output_folder, output_filename)

            # Schrijf het gegenereerde HTML-bestand naar de outputmap
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(rendered_html)

            # Print een bevestiging in de terminal
            print(f"HTML gegenereerd: {output_filename}")