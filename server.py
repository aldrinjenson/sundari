from flask import Flask, render_template, request, jsonify
from src.vision import configure_gemini_api, create_model, describe_image
import os
import json
from datetime import datetime

app = Flask(__name__)

# Configure Gemini API
configure_gemini_api()

# Create the Gemini model
model = create_model()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed", methods=["POST"])
def video_feed():
    if "video" not in request.files:
        return jsonify({"error": "No video file part"}), 400

    video_file = request.files["video"]
    # image_path = str(datetime.now())

    if not os.path.exists("images"):
        os.makedirs("images")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    image_name = f"frame_{timestamp}.jpg"
    image_path = os.path.join("images", image_name)

    video_file.save(image_path)

    description = describe_image(model, image_path, mime_type="image/jpeg")

    file_path = "descriptions.json"
    with open(file_path, "r") as file:
        existing_data = json.load(file)
    new_description = {
        "description": description,
        "time_taken": str(datetime.now()),
    }
    existing_data.append(new_description)
    with open(file_path, "w") as file:
        json.dump(existing_data, file, indent=4)

    return description


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
