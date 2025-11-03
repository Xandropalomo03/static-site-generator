import os
import markdown

def html_generator(folder_path):
    for filename in os.listdir(folder_path):
        if filename.endswith(".md"):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, 'r', encoding='utf-8') as file:
                md_content = file.read()
                html_content = markdown.markdown(md_content)
                print(f"HTML content for {filename}:\n{html_content}\n")
pages = "content/pages"
posts = "content/posts"
html_generator(pages)
html_generator(posts)