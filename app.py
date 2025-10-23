from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.secret_key = "your-secret-key-here"


@app.route("/")
def index():
    """Main page"""
    return render_template("index.html")


@app.route("/api/status")
def status():
    """API endpoint to check status"""
    return jsonify(
        {"status": "running", "message": "Flask app is ready for development"}
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
