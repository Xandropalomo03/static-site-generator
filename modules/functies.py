import os
import markdown
import frontmatter

def html_generator(folder_path):
    for filename in os.listdir(folder_path):
        if filename.endswith(".md"):
            file_path = os.path.join(folder_path, filename)

            # Laad frontmatter + inhoud
            post = frontmatter.load(file_path)

            # Metadata tonen
            print(f"\n--- {filename} ---")
            print("Metadata:")
            for key, value in post.metadata.items():
                print(f"{key}: {value}")

            # Markdown omzetten naar HTML
            html_content = markdown.markdown(post.content)

            # HTML tonen
            print("\nHTML:")
            print(html_content)