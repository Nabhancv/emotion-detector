from flask import Flask, request, render_template_string
from EmotionDetection import emotion_detector

app = Flask(__name__)


HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Emotion Detection</title>
</head>
<body>
    <h2>Emotion Detection App</h2>
    <form method="POST">
        <input type="text" name="text" placeholder="Enter text">
        <button type="submit">Analyze</button>
    </form>
    <p>{{ result }}</p>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form.get("text")

        if not text:
            result = "Invalid text! Please try again!"
        else:
            response = emotion_detector(text)
            if response is None:
                result = "Invalid text! Please try again!"
            else:
                result = f"Dominant emotion: {response['dominant_emotion']}"

    return render_template_string(HTML_TEMPLATE, result=result)


if __name__ == "__main__":
    app.run(debug=True)