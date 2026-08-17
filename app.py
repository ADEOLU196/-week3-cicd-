from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Week 3 CI/CD Project</title>
        </head>
        <body>
            <h1>🚀 Flask CI/CD Pipeline</h1>
            <p>My Python application is running successfully!</p>
            <p>Built with Flask, Docker, GitHub Actions and AWS.</p>
        </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
