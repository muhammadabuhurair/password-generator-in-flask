import secrets
import string
import math

from flask import Flask, render_template, request

app = Flask(__name__)

AMBIGUOUS = "Il1O0"
ARC_LENGTH = 283
MAX_BITS_FOR_DIAL = 80


def build_charset(use_upper, use_lower, use_digits, use_symbols, avoid_ambiguous):
    charset = ""
    if use_upper:
        charset += string.ascii_uppercase
    if use_lower:
        charset += string.ascii_lowercase
    if use_digits:
        charset += string.digits
    if use_symbols:
        charset += "!@#$%^&*()-_=+[]{};:,.`~?/"

    if avoid_ambiguous:
        charset = "".join(c for c in charset if c not in AMBIGUOUS)

    return charset


def entropy_bits(length, pool_size):
    if pool_size <= 1 or length <= 0:
        return 0
    return round(length * math.log2(pool_size), 1)


def strength_label(bits):
    if bits < 28:
        return "weak"
    if bits < 45:
        return "fair"
    if bits < 60:
        return "strong"
    return "very strong"


def dial_geometry(bits):
    ratio = min(bits / MAX_BITS_FOR_DIAL, 1)
    offset = round(ARC_LENGTH - ratio * ARC_LENGTH, 1)
    angle = round(-90 + ratio * 180, 1)
    return offset, angle


@app.route("/", methods=["GET", "POST"])
def index():
    form_defaults = {
        "length": 16,
        "uppercase": True,
        "lowercase": True,
        "digits": True,
        "symbols": True,
        "avoid_ambiguous": False,
    }

    password = None
    error = None
    bits = 0
    strength = None
    dial_offset, dial_angle = dial_geometry(0)

    if request.method == "POST":
        length = int(request.form.get("length", 16))
        length = max(4, min(length, 128))

        use_upper = "uppercase" in request.form
        use_lower = "lowercase" in request.form
        use_digits = "digits" in request.form
        use_symbols = "symbols" in request.form
        avoid_ambiguous = "avoid_ambiguous" in request.form

        form_defaults.update({
            "length": length,
            "uppercase": use_upper,
            "lowercase": use_lower,
            "digits": use_digits,
            "symbols": use_symbols,
            "avoid_ambiguous": avoid_ambiguous,
        })

        charset = build_charset(use_upper, use_lower, use_digits, use_symbols, avoid_ambiguous)

        if not charset:
            error = "Select at least one character type."
        else:
            password = "".join(secrets.choice(charset) for _ in range(length))
            bits = entropy_bits(length, len(charset))
            strength = strength_label(bits)
            dial_offset, dial_angle = dial_geometry(bits)

    return render_template(
        "index.html",
        form=form_defaults,
        password=password,
        error=error,
        bits=bits,
        strength=strength,
        dial_offset=dial_offset,
        dial_angle=dial_angle,
    )


if __name__ == "__main__":
    app.run(debug=True)
