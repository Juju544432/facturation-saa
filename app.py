from flask import Flask, request, send_file, jsonify
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"status": "ok", "message": "API de facturation active !"})

@app.route("/facture", methods=["POST"])
def generate_facture():
    try:
        data = request.json
        client = data.get("client", "Client Test")
        prestation = data.get("prestation", "Service")
        montant_ht = float(data.get("montant_ht", 100))
        tva_rate = 0.20
        tva = montant_ht * tva_rate
        total_ttc = montant_ht + tva

        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, 800, f"FACTURE")
        c.setFont("Helvetica", 12)
        c.drawString(50, 770, f"Client : {client}")
        c.drawString(50, 750, f"Prestation : {prestation}")
        c.drawString(50, 730, f"Montant HT : {montant_ht:.2f} €")
        c.drawString(50, 710, f"TVA (20%) : {tva:.2f} €")
        c.drawString(50, 690, f"Total TTC : {total_ttc:.2f} €")
        c.showPage()
        c.save()
        buffer.seek(0)

        return send_file(buffer, as_attachment=True, download_name="facture.pdf", mimetype="application/pdf")
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
