from pathlib import Path
import json, joblib, numpy as np, torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, roc_auc_score
from xgboost import XGBClassifier
from src.models.net import DiagnosticMLP

OUT = Path("artifacts")
OUT.mkdir(exist_ok=True)
torch.manual_seed(17)
np.random.seed(17)
FEATURES = {
 "diabetes": ["pregnancies","glucose","blood_pressure","skin_thickness","insulin","bmi","diabetes_pedigree","age"],
 "heart": ["age","resting_blood_pressure","cholesterol","max_heart_rate","oldpeak","sex","chest_pain_type","fasting_blood_sugar"],
 "breast_cancer": ["mean_radius","mean_texture","mean_perimeter","mean_area","mean_smoothness","mean_compactness"]
}

def train_one(name, features):
    X, y = make_classification(n_samples=1800, n_features=len(features),
        n_informative=max(3,len(features)-2), n_redundant=1, weights=[.52,.48],
        class_sep=1.15, flip_y=.04, random_state=100+len(name))
    X, y = X.astype(np.float32), y.astype(np.int64)
    Xtr, Xte, ytr, yte = train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
    scaler = StandardScaler()
    a, b = scaler.fit_transform(Xtr).astype(np.float32), scaler.transform(Xte).astype(np.float32)
    net = DiagnosticMLP(len(features))
    opt, loss_fn = torch.optim.Adam(net.parameters(),lr=.008), nn.CrossEntropyLoss()
    loader = DataLoader(TensorDataset(torch.tensor(a),torch.tensor(ytr)),batch_size=64,shuffle=True)
    net.train()
    for _ in range(18):
        for xb,yb in loader:
            opt.zero_grad(); loss=loss_fn(net(xb),yb); loss.backward(); opt.step()
    net.eval()
    with torch.no_grad():
        nn_prob=torch.softmax(net(torch.tensor(b)),dim=1)[:,1].numpy()
    xgb=XGBClassifier(n_estimators=100,max_depth=3,learning_rate=.06,subsample=.9,
        colsample_bytree=.9,eval_metric="logloss",random_state=42,n_jobs=2)
    xgb.fit(a,ytr); prob=xgb.predict_proba(b)[:,1]
    torch.save(net.state_dict(),OUT/f"{name}_pytorch.pt")
    joblib.dump(xgb,OUT/f"{name}_xgboost.joblib")
    joblib.dump(scaler,OUT/f"{name}_scaler.joblib")
    metrics={"synthetic_holdout_accuracy":round(float(accuracy_score(yte,(prob>=.5).astype(int))),4),
      "synthetic_holdout_auc":round(float(roc_auc_score(yte,prob)),4),
      "pytorch_holdout_accuracy":round(float(accuracy_score(yte,(nn_prob>=.5).astype(int))),4),
      "warning":"Synthetic demonstration data; not clinical performance."}
    return {"features":features,"metrics":metrics}

def main():
    manifest={name:train_one(name,features) for name,features in FEATURES.items()}
    (OUT/"manifest.json").write_text(json.dumps(manifest,indent=2))
    for name,item in manifest.items(): print(name,item["metrics"])
    print("Model artifacts saved to",OUT.resolve())

if __name__=="__main__": main()
