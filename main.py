from modules.functies import html_generator 

# Define the paths to the content folders
pages = "content/pages"
posts = "content/posts"
# Generate HTML for pages and posts
pages_html = html_generator(pages)
posts_html = html_generator(posts)

if __name__ == "__main__":
    pass