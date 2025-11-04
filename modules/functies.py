import os
import markdown
import frontmatter
from jinja2 import Environment, FileSystemLoader

# Deze functie zet de inhoud van een Markdown-bestand om naar HTML
# Hiervoor wordt de 'markdown' bibliotheek gebruikt
def convert_markdown_to_html(markdown_text):
    return markdown.markdown(markdown_text)

# Deze functie laadt een Jinja-template uit de map 'templates'
# Standaard wordt het bestand 'base.html' gebruikt als template
def load_template(template_name="base.html"):
    env = Environment(loader=FileSystemLoader("templates"))
    return env.get_template(template_name)

# Deze functie verwerkt één Markdown-bestand:
# - leest de frontmatter en inhoud
# - zet de inhoud om naar HTML
# - vult de Jinja-template met metadata en HTML
# - schrijft het resultaat weg als een HTML-bestand in de outputmap
def process_markdown_file(file_path, template, output_folder):
    # Laad het Markdown-bestand inclusief YAML-frontmatter
    post = frontmatter.load(file_path)

    # Zet de Markdown-inhoud om naar HTML
    html_content = convert_markdown_to_html(post.content)

    # Vul de HTML-template met gegevens uit de frontmatter en de HTML-inhoud
    rendered_html = template.render(
        title=post.get("title", "Geen titel"),      # Titel van de pagina
        author=post.get("author", "Onbekend"),       # Auteur van de pagina
        date=post.get("date", "Onbekend"),           # Datum van publicatie
        content=html_content                         # De HTML-versie van de inhoud
    )

    # Bepaal de naam van het outputbestand op basis van de originele bestandsnaam
    filename = os.path.basename(file_path)
    output_filename = filename.replace(".md", ".html")
    output_path = os.path.join(output_folder, output_filename)

    # Schrijf het gegenereerde HTML-bestand naar de outputmap
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(rendered_html)

    # Toon in de terminal welk bestand is gegenereerd
    print(f"HTML gegenereerd: {output_filename}")

# Deze functie doorloopt alle Markdown-bestanden in een opgegeven map
# Voor elk bestand wordt de HTML gegenereerd en opgeslagen in de map '_site'
def html_generator(folder_path):
    # Laad de HTML-template die gebruikt wordt voor alle pagina's
    template = load_template()

    # Zorg dat de outputmap '_site' bestaat (maak aan indien nodig)
    output_folder = "_site"
    os.makedirs(output_folder, exist_ok=True)

    # Doorloop alle bestanden in de opgegeven map
    for filename in os.listdir(folder_path):
        # Verwerk alleen bestanden die eindigen op '.md'
        if filename.endswith(".md"):
            file_path = os.path.join(folder_path, filename)
            process_markdown_file(file_path, template, output_folder)