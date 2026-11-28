import os
import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Eğitilmiş modeli ve temizlenmiş veri setini yükle
model = joblib.load(os.path.join("models", "delay_risk_model.joblib"))
df = pd.read_csv(os.path.join("data", "clean_shipments.csv"))

# Dropdown menüler için tekil seçenekleri hazırla
OPTIONS = {
    "shipping_modes": sorted(df["shipping_mode"].unique().tolist()),
    "payment_types": sorted(df["type"].unique().tolist()),
    "segments": sorted(df["customer_segment"].unique().tolist()),
    "markets": sorted(df["market"].unique().tolist()),
    "regions": sorted(df["order_region"].unique().tolist()),
    "departments": sorted(df["department_name"].unique().tolist()),
    "categories": sorted(df["category_name"].unique().tolist()),
}


@app.route("/", methods=["GET", "POST"])
def index():
    prediction_result = None
    form_data = {}

    if request.method == "POST":
        form_data = request.form.to_dict()

        input_data = pd.DataFrame([{
            "type": form_data["payment_type"],
            "days_for_shipment_scheduled": int(form_data["days_scheduled"]),
            "customer_segment": form_data["customer_segment"],
            "market": form_data["market"],
            "category_name": form_data["category_name"],
            "sales": float(form_data["sales"]),
            "department_name": form_data["department_name"],
            "order_item_quantity": int(form_data["quantity"]),
            "order_item_discount_rate": float(form_data["discount_rate"]),
            "shipping_mode": form_data["shipping_mode"],
            "order_region": form_data["order_region"],
            "order_hour": int(form_data["order_hour"]),
            "order_dayofweek": int(form_data["order_dayofweek"]),
            "order_month": int(form_data["order_month"]),
        }])

        risk_prob = model.predict_proba(input_data)[0][1] * 100
        is_high_risk = risk_prob >= 50.0

        prediction_result = {
            "probability": round(risk_prob, 1),
            "is_high_risk": is_high_risk,
            "title": "YÜKSEK GECİKME RİSKİ" if is_high_risk else "DÜŞÜK RİSK - ZAMANINDA TESLİMAT",
            "message": (
                "Bu sevkiyatın planlanan süreyi aşma ihtimali yüksek. Taşıma modunu yükseltmeyi, "
                "planlanan süreyi revize etmeyi veya öncelikli elleçleme planlamayı değerlendirin."
                if is_high_risk
                else "Sevkiyatın planlanan tarihte gerçekleşmesi bekleniyor. Standart operasyon akışı uygundur."
            ),
        }

    return render_template(
        "index.html",
        options=OPTIONS,
        result=prediction_result,
        form_data=form_data,
        total_orders=f"{len(df):,}",
        avg_delay=round(df["late_delivery_risk"].mean() * 100, 1),
        avg_days=round(df["days_for_shipment_scheduled"].mean(), 1),
    )


if __name__ == "__main__":
    app.run(debug=True)
