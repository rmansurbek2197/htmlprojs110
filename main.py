from PIL import Image
from io import BytesIO
from flask import Flask, render_template_string, send_file

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Semantic teglar</title>
    <style>
        header {
            background-color: #f0f0f0;
            padding: 20px;
            text-align: center;
        }
        main {
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 20px;
        }
        section {
            background-color: #f7f7f7;
            padding: 20px;
            margin-bottom: 20px;
            border: 1px solid #ddd;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        }
        article {
            background-color: #fff;
            padding: 20px;
            margin-bottom: 20px;
            border: 1px solid #ddd;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        }
        footer {
            background-color: #f0f0f0;
            padding: 20px;
            text-align: center;
            clear: both;
        }
    </style>
</head>
<body>
    <header>
        <h1>Semantic teglar</h1>
    </header>
    <main>
        <section>
            <h2>Section 1</h2>
            <p>This is section 1</p>
        </section>
        <section>
            <h2>Section 2</h2>
            <p>This is section 2</p>
        </section>
        <article>
            <h2>Article</h2>
            <p>This is article</p>
        </article>
    </main>
    <footer>
        <p>&copy; 2024</p>
    </footer>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(html)

if __name__ == "__main__":
    app.run()