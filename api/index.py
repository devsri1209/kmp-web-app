from flask import Flask, render_template, request
import time

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

# ---------------- KMP ALGORITHM ---------------- #

def computeLPSArray(pat):
    m = len(pat)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:
        if pat[i] == pat[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def KMPSearch(pat, txt):
    m = len(pat)
    n = len(txt)

    lps = computeLPSArray(pat)

    i = 0
    j = 0

    positions = []

    while i < n:

        if pat[j] == txt[i]:
            i += 1
            j += 1

        if j == m:
            positions.append(i - j)
            j = lps[j - 1]

        elif i < n and pat[j] != txt[i]:

            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return positions, lps


# ---------------- ROUTES ---------------- #

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        text = request.form["text"]
        pattern = request.form["pattern"]

        start_time = time.time()

        positions, lps = KMPSearch(pattern, text)

        end_time = time.time()

        result = {
            "text_length": len(text),
            "pattern_length": len(pattern),
            "positions": positions,
            "count": len(positions),
            "lps": lps,
            "execution_time": round(end_time - start_time, 6)
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)