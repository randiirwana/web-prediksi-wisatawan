# app.py
from flask import Flask, render_template, request, send_file
import pandas as pd
from monte_carlo import load_data, monte_carlo_forecast
import io
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result_table = None
    chart_data = None
    if request.method == "POST":
        years = int(request.form.get("years", 5))
        n_sim = int(request.form.get("n_sim", 5000))
        series = load_data()
        sims, summary = monte_carlo_forecast(series, years_ahead=years, n_sim=n_sim)
        # prepare data for charting (JSON)
        chart_data = {
            "years": list(summary.index.astype(str)),
            "mean": summary['mean'].round().astype(int).tolist(),
            "p05": summary['p05'].round().astype(int).tolist(),
            "p95": summary['p95'].round().astype(int).tolist()
        }
        result_table = summary.round(0).astype(int).to_dict(orient="index")
        # store sims to session? For simplicity we render directly
    return render_template("index.html", chart_data=chart_data, result_table=result_table)

@app.route("/download")
def download_simulations():
    series = load_data()
    sims, _ = monte_carlo_forecast(series, years_ahead=5, n_sim=5000)
    buf = io.StringIO()
    sims.to_csv(buf, index=False)
    buf.seek(0)
    return send_file(io.BytesIO(buf.getvalue().encode()),
                     mimetype="text/csv",
                     download_name="simulations.csv",
                     as_attachment=True)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = bool(os.environ.get("FLASK_DEBUG", False))
    app.run(host="0.0.0.0", port=port, debug=debug)
