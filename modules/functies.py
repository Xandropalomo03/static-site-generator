import os
import markdown
import frontmatter

import os
import markdown
import frontmatter
from jinja2 import Environment, FileSystemLoader

def html_generator(folder_path):
    env = Environment(loader=FileSystemLoader("templates"))
    template = env.get_template("base.html")

    output_folder = "_site"
    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(folder_path):
        if filename.endswith(".md"):
            file_path = os.path.join(folder_path, filename)
            post = frontmatter.load(file_path)

            html_content = markdown.markdown(post.content)

            rendered_html = template.render(
                title=post.get("title", "Geen titel"),
                author=post.get("author", "Onbekend"),
                date=post.get("date", "Onbekend"),
                content=html_content
            )

            output_filename = filename.replace(".md", ".html")
            output_path = os.path.join(output_folder, output_filename)

            with open(output_path, "w", encoding="utf-8") as f:
                f.write(rendered_html)

            print(f"✔ HTML gegenereerd: {output_filename}")