import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, roc_auc_score

data_path= os.path.join("data", "clean_shipments.csv")
df=pd.read_csv(data_path)

X= df.drop(columns=["late_delivery_risk"])
y= df["late_delivery_risk"]

X_train, X_test, y_train, y_test= train_test_split(
    X,y, test_size=0.2, random_state=42, stratify=y
)

categorical_cols= X.select_dtypes(exclude= ["object"]).columns.tolist()
numeric_cols= X.select_dtypes(exclude= ["object"]).columns.tolist()

preprocessor= ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ("num", "passthrough", numeric_cols),

    ]
)

model_pipeline= Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)),

    ]
)

print("Model Eğitiliyor Lütfen Bekleyin!")
model_pipeline.fit(X_train, y_train)

y_pred= model_pipeline.predict(X_test)
y_prob=model_pipeline.predict_proba(X_test)[:,1]

print(f"\n Doğruluk : %{accuracy_score(y_test, y_pred)* 100:.2f}")
print(f"ROC-AUC Skoru: {roc_auc_score(y_test, y_prob):.4f}")
print(f"\nSınıflandırma Raporu:\n", classification_report(y_test, y_pred))

model_path= os.path.join("models", "delay_risk_model.joblib")
joblib.dump(model_pipeline, model_path)
print(f"Model Başarıyla Kaydedildi. {model_path}")


           
