from flask import Flask, render_template
import calendar
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def calendario():
    ahora = datetime.now()
    cal = calendar.month(ahora.year, ahora.month)
    return render_template("index.html", calendario=cal)

if __name__ == "__main__":
   app.run(debug=True)
