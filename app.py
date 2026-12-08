from flask import Flask, render_template, request, Response
from prometheus_client import Counter, generate_latest

app = Flask(__name__)

# 1. Create Prometheus Counter
REQUEST_COUNT = Counter(
    'request_count',
    'Total number of requests',
    ['method', 'endpoint']
)

# 2. Count every incoming request
@app.before_request
def count_requests():
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.endpoint or "unknown"
    ).inc()


@app.route('/')
def index():
    return "Hello, World!"


@app.route("/health")
def health():
    return {"status": "Application is running"}


@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype="text/plain"
    )


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return "hello welcome to about page:"


@app.route("/contact")
def contact():
    return "hello welcome to contact page:"


@app.route("/<username>")
def user(username):
    return f"hello welcome to {username} page:"


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    if request.method == "POST":
        username = request.form.get("username")
        return f"Login form submitted for {username}"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)