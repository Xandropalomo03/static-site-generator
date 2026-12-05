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

    # Verzamel alle relevante info in één keer
    bestanden = []
    for filename in os.listdir(folder_path):
        if filename.endswith(".md"):
            file_path = os.path.join(folder_path, filename)
            post = frontmatter.load(file_path)
            html_content = markdown.markdown(post.content)
            output_filename = os.path.splitext(filename)[0] + ".html"
            output_path = os.path.join(output_folder, output_filename)

            bestanden.append({
                "filename": filename,
                "file_path": file_path,
                "post": post,
                "html_content": html_content,
                "output_filename": output_filename,
                "output_path": output_path
            })

    # Bouw navigatie op basis van alle bestanden
    navigatie = [
        {
            "name": os.path.splitext(item["filename"])[0],
            "url": item["output_filename"]
        }
        for item in bestanden
    ]

    # Genereer HTML-bestanden
    for item in bestanden:
        rendered_html = template.render(
            title=item["post"].get("title", "Geen titel"),
            author=item["post"].get("author", "Onbekend"),
            date=item["post"].get("date", "Onbekend"),
            content=item["html_content"],
            navigation=navigatie
        )

        with open(item["output_path"], "w", encoding="utf-8") as f:
            f.write(rendered_html)

        print(f"HTML gegenereerd: {item['output_filename']}")