from flask import Flask, request, render_template, send_file
import img2pdf
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert_to_pdf():
    if "file" not in request.files:
        return "No file uploaded"

    file = request.files["file"]
    if file.filename == "":
        return "No selected file"

    # Save uploaded image
    img_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(img_path)

    # Output PDF path
    pdf_path = os.path.splitext(img_path)[0] + ".pdf"

    # Convert to PDF with 75 DPI
    with open(pdf_path, "wb") as f:
        f.write(img2pdf.convert(img_path, dpi=75))

    # Return PDF for download
    return send_file(pdf_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
