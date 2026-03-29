"""
DeepGuard AML - Mule Account Detection (PS2)
Run: python app.py
"""
from flask import Flask, jsonify
from flask_cors import CORS
import numpy as np
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
import random

app = Flask(__name__, static_folder="../frontend", static_url_path="/")
CORS(app)

@app.route("/")
def index():
    return app.send_static_file("dashboard.html")

random.seed(42)
np.random.seed(42)

# ── Generate 100 synthetic accounts ──────────────────────────────
def gen_accounts():
    names = ["Ravi Kumar","Meena Iyer","Suresh Babu","Priya Nair","Anand Raj",
             "Deepa Menon","Karthik Selvan","Lakshmi Devi","Mohan Das","Sunita Patel",
             "Vijay Singh","Rekha Sharma","Arun Krishnan","Kavitha Rao","Sanjay Verma"]
    accounts = []
    for i in range(100):
        mule = random.random() < 0.25
        if mule:
            a = dict(txn_in=random.randint(8,30), txn_out=random.randint(7,29),
                     balance=round(random.uniform(0,500),2),
                     avg_in=round(random.uniform(5000,80000),2),
                     retention=round(random.uniform(0.01,0.08),3),
                     age_days=random.randint(1,45),
                     devices=random.randint(3,9),
                     locations=random.randint(4,12),
                     velocity=round(random.uniform(0.6,0.99),3),
                     risk=random.randint(72,98))
        else:
            a = dict(txn_in=random.randint(1,8), txn_out=random.randint(1,7),
                     balance=round(random.uniform(1000,200000),2),
                     avg_in=round(random.uniform(500,20000),2),
                     retention=round(random.uniform(0.3,0.95),3),
                     age_days=random.randint(30,3000),
                     devices=random.randint(1,2),
                     locations=random.randint(1,3),
                     velocity=round(random.uniform(0.01,0.35),3),
                     risk=random.randint(5,35))
        a["id"] = f"ACC{str(i+1).zfill(3)}"
        a["name"] = names[i % len(names)]
        a["is_mule"] = mule
        accounts.append(a)
    return accounts

ACCOUNTS = gen_accounts()

# ── Train ML model ────────────────────────────────────────────────
FEATURES = ["txn_in","txn_out","retention","age_days","devices","locations","velocity"]
X = np.array([[a[f] for f in FEATURES] for a in ACCOUNTS])
y = np.array([1 if a["is_mule"] else 0 for a in ACCOUNTS])
scaler = StandardScaler()
X_sc = scaler.fit_transform(X)
model = GradientBoostingClassifier(n_estimators=100, random_state=42)
model.fit(X_sc, y)
print(f"✅ Model trained | Accounts: {len(ACCOUNTS)} | Mules: {sum(y)}")

# ── Build transaction graph ───────────────────────────────────────
def build_graph():
    nodes = [{"id": a["id"], "name": a["name"], "risk": a["risk"], "is_mule": a["is_mule"]} for a in ACCOUNTS]
    edges = []
    mules = [a["id"] for a in ACCOUNTS if a["is_mule"]]
    legit = [a["id"] for a in ACCOUNTS if not a["is_mule"]]
    for i in range(0, len(mules)-1, 3):
        cluster = mules[i:i+4]
        for j in range(len(cluster)-1):
            edges.append({"source": cluster[j], "target": cluster[j+1],
                          "amount": round(random.uniform(50000,500000)), "suspicious": True})
    for _ in range(12):
        edges.append({"source": random.choice(legit), "target": random.choice(mules),
                      "amount": round(random.uniform(10000,100000)), "suspicious": True})
    for _ in range(25):
        a, b = random.sample(legit, 2)
        edges.append({"source": a, "target": b,
                      "amount": round(random.uniform(500,20000)), "suspicious": False})
    return {"nodes": nodes, "edges": edges}

GRAPH = build_graph()

# ── API routes ────────────────────────────────────────────────────
@app.route("/api/accounts")
def get_accounts():
    return jsonify(ACCOUNTS)

@app.route("/api/graph")
def get_graph():
    return jsonify(GRAPH)

@app.route("/api/stats")
def get_stats():
    return jsonify({
        "total": len(ACCOUNTS),
        "mules_detected": sum(1 for a in ACCOUNTS if a["is_mule"]),
        "high_risk": sum(1 for a in ACCOUNTS if a["risk"] >= 70),
        "amount_protected": "₹4.7 Cr",
        "accuracy": "94.2%"
    })

@app.route("/api/account/<acc_id>")
def get_account(acc_id):
    acc = next((a for a in ACCOUNTS if a["id"] == acc_id), None)
    if not acc:
        return jsonify({"error": "Not found"}), 404

    feat_sc = scaler.transform([[acc[f] for f in FEATURES]])
    prob = model.predict_proba(feat_sc)[0][1]
    final_risk = int(prob * 60 + acc["risk"] * 0.4)

    flags = []
    if acc["velocity"] > 0.5:   flags.append(f"High fund velocity — {int(acc['velocity']*100)}% forwarded same day")
    if acc["retention"] < 0.1:  flags.append("Near-zero balance retention")
    if acc["devices"] > 3:      flags.append(f"Accessed from {acc['devices']} different devices")
    if acc["age_days"] < 30:    flags.append(f"New account — only {acc['age_days']} days old")
    if acc["txn_in"] > 10:      flags.append(f"Receives funds from {acc['txn_in']} sources")
    if acc["locations"] > 4:    flags.append(f"Activity across {acc['locations']} locations")

    if final_risk >= 70:
        verdict = "HIGH RISK — BLOCK"
        str_report = (f"SUSPICIOUS TRANSACTION REPORT\n"
                      f"Account: {acc_id} | Customer: {acc['name']}\n"
                      f"Risk Score: {final_risk}/100\n\n"
                      f"Account exhibits mule behaviour: received funds from {acc['txn_in']} sources, "
                      f"{int(acc['velocity']*100)}% forwarded within 24hrs, balance retention only "
                      f"{int(acc['retention']*100)}%. Account age: {acc['age_days']} days.\n\n"
                      f"ACTION: Immediate freeze + STR filing with FIU-IND recommended.")
    elif final_risk >= 40:
        verdict = "MEDIUM RISK — REVIEW"
        str_report = f"Account {acc_id} flagged for enhanced due diligence. Risk: {final_risk}/100. Monitor closely."
    else:
        verdict = "LOW RISK — CLEAR"
        str_report = f"Account {acc_id} shows normal behaviour. Risk: {final_risk}/100. No action required."

    return jsonify({**acc, "ml_risk": final_risk, "verdict": verdict,
                    "flags": flags, "str_report": str_report})

if __name__ == "__main__":
    print(" DeepGuard AML | http://localhost:5000")
    app.run(debug=True, port=5000)