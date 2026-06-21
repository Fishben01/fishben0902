from pathlib import Path
from flask import Flask, render_template

app = Flask(__name__)

DATA_DIR = Path("/app/data")
VISITS_FILE = DATA_DIR / "visits.txt"


def get_visit_count():
    """Store a simple counter on the mounted Kubernetes PersistentVolume."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if VISITS_FILE.exists():
        try:
            count = int(VISITS_FILE.read_text().strip())
        except ValueError:
            count = 0
    else:
        count = 0

    count += 1
    VISITS_FILE.write_text(str(count))
    return count


@app.route("/")
def hello_world():
    visits = get_visit_count()
    return render_template("index.html", visits=visits)


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3001)
