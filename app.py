from flask import Flask, render_template, request, jsonify
from deepforest import main
import cv2
import numpy as np
import os
import uuid
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

print("Loading DeepForest Model...")

model = main.deepforest()
model.load_model()

print("DeepForest Model Ready!")


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


def analyze_tree_image(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Invalid image")
    # Convert BGR to RGB
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Tree Detection
    predictions = model.predict_image(
        image=image_rgb,
    )

    tree_count = len(predictions)

    # Green Area Detection
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    lower_green = np.array([25, 35, 30])
    upper_green = np.array([100, 255, 255])

    mask = cv2.inRange(hsv, lower_green, upper_green)

    total_pixels = mask.size
    green_pixels = cv2.countNonZero(mask)

    canopy_density = (green_pixels / total_pixels) * 100

    # Draw Bounding Boxes
    for _, row in predictions.iterrows():

        x1 = int(row["xmin"])
        y1 = int(row["ymin"])
        x2 = int(row["xmax"])
        y2 = int(row["ymax"])

        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

    return {
        "total_trees": tree_count,
        "canopy_density": round(canopy_density, 2),
        "image": image
    }

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "message": "DeepForest Backend Running!"
    })


@app.route("/upload", methods=["POST"])
def upload_image():

    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({"error": "Please select an image"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid image format"}), 400

    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    try:

        unique_name = str(uuid.uuid4()) + "_" + filename

        image_path = os.path.join(
            UPLOAD_FOLDER,
            unique_name
        )

        file.save(image_path)

        results = analyze_tree_image(image_path)

        result_filename = "result_" + unique_name

        result_path = os.path.join(
            UPLOAD_FOLDER,
            result_filename
        )

        cv2.imwrite(result_path, results["image"])

        return jsonify({
            "status": "success",
            "message": "Tree Analysis Completed!",
            "total_trees": results["total_trees"],
            "canopy_density": results["canopy_density"],
            "image_url": "/" + result_path.replace("\\", "/")
        })

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":

    print("Starting Tree Canopy Analysis Server...")

    app.run(debug=True, use_reloader=False)