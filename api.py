from flask import Flask, request
import pyfiglet
import random

app = Flask(__name__)


@app.route("/api/ascii/fonts", methods=["GET"])
def get_fonts():
    fonts = pyfiglet.FigletFont.getFonts()
    return fonts, 200


@app.route("/api/ascii/fonts/<string:font_name>", methods=["GET"])
def get_font_info(font_name):
    font_info = pyfiglet.FigletFont.infoFont(font_name)
    return font_info, 200


@app.route("/api/ascii", methods=["POST"])
def convert_text():
    if not request.is_json:
        return "No JSON received!", 400

    data = request.get_json()
    text = data.get("text")
    font = data.get("font")

    return pyfiglet.figlet_format(text, font=font), 200


@app.route("/api/ascii/random", methods=["POST"])
def convert_text_random():
    if not request.is_json:
        return "No JSON received!", 400

    fonts = pyfiglet.FigletFont.getFonts()
    index = random.randrange(len(fonts))

    data = request.get_json()
    text = data.get("text")

    return pyfiglet.figlet_format(text, font=fonts[index])
