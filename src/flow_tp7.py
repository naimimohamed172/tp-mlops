import pandas as pd, requests, mlflow
from prefect import flow, task
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

@task(name="charger_donnees", retries=2, retry_delay_seconds=2)
def charger_donnees():
    df = pd.read_csv("data/transactions.csv")
    return df

@task(name="entrainer_et_logger")
def entrainer_et_logger(df):
    X, y = df.drop(columns="fraude"), df["fraude"]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(Xtr, ytr)
    f1 = f1_score(yte, clf.predict(Xte))

    mlflow.set_tracking_uri("http://127.0.0.1:5000")
    mlflow.set_experiment("tp7-prefect-orchestration")
    with mlflow.start_run(run_name="prefect-rf-run"):
        mlflow.log_param("n_estimators", 100)
        mlflow.log_metric("f1", f1)
    return round(f1, 4)

@task(name="verifier_api_flaml")
def verifier_api_flaml():
    url = "http://127.0.0.1:8101/invocations"
    payload = {"dataframe_records": [{"montant": 8500.0, "anciennete": 3, "freq_24h": 9, "nuit": 1}]}
    r = requests.post(url, json=payload, timeout=5)
    return r.status_code, r.json()

@flow(name="pipeline-fraude-tp7")
def pipeline_fraude():
    df = charger_donnees()
    f1 = entrainer_et_logger(df)
    status, pred = verifier_api_flaml()
    print(f"=== TERMINE | F1={f1} | API 8101 HTTP {status} | Pred={pred} ===")

if __name__ == "__main__":
    pipeline_fraude()
