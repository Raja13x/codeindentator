from flask import Flask, render_template, request, send_file
from formatter import format_code

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    formatted_code = ""
    source_code = ""
    lang = "python"

    if request.method == "POST":
        source_code = request.form.get("code","")
        lang = request.form.get("lang","python")
        formatted_code = format_code(source_code, lang)

    return render_template("index.html",
                           formatted_code=formatted_code,
                           source_code=source_code,
                           lang=lang)

@app.route("/download", methods=["POST"])
def download():
    code = request.form.get("formatted","")
    with open("formatted_code.txt","w",encoding="utf-8") as f:
        f.write(code)
    return send_file("formatted_code.txt",as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)