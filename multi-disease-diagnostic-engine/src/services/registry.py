import json, joblib, numpy as np
from pathlib import Path

class ModelRegistry:
    def __init__(self, model_dir: Path):
        self.model_dir, self.models, self.loaded = model_dir, {}, False
    def load(self):
        path=self.model_dir/"manifest.json"
        if not path.exists(): return
        manifest=json.loads(path.read_text())
        for name,item in manifest.items():
            self.models[name]={"features":item["features"],
                "model":joblib.load(self.model_dir/f"{name}_xgboost.joblib"),
                "scaler":joblib.load(self.model_dir/f"{name}_scaler.joblib"),
                "metrics":item["metrics"]}
        self.loaded=True
    def predict(self,name,values):
        if name not in self.models:
            raise RuntimeError("Models not trained. Run: python -m src.training.train_models")
        entry=self.models[name]
        row=np.array([[values[k] for k in entry["features"]]],dtype=float)
        p=float(entry["model"].predict_proba(entry["scaler"].transform(row))[0,1])
        return {"model":name,"demo_prediction":"Class 1" if p>=.5 else "Class 0",
            "class_1_probability":round(p,4),"synthetic_holdout_metrics":entry["metrics"],
            "disclaimer":"Synthetic-data educational output only; not a diagnosis or medical advice."}
