import os,json
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/"data"
DISEASES=json.loads((BASE/"disease_knowledge.json").read_text(encoding="utf-8"))
MODEL=os.getenv("CROPSE_DISEASE_ONNX",""); LABELS=os.getenv("CROPSE_DISEASE_LABELS","")

def predict(path):
    if not MODEL or not Path(MODEL).exists(): return None
    try:
        import onnxruntime as ort
        from PIL import Image
        import numpy as np
        s=ort.InferenceSession(MODEL,providers=["CPUExecutionProvider"])
        if not LABELS or not Path(LABELS).is_file(): return None
        labels=json.loads(Path(LABELS).read_text(encoding="utf-8"))
        x=np.asarray(Image.open(path).convert("RGB").resize((224,224)),dtype=np.float32)/255
        x=np.transpose(x,(2,0,1))[None]
        y=s.run(None,{s.get_inputs()[0].name:x})[0][0]
        if len(y)!=len(labels): return None
        # Convert logits to probabilities; preserve already-normalized outputs.
        y=np.asarray(y,dtype=np.float64)
        if np.any(y<0) or not np.isclose(y.sum(),1.0,atol=.02):
            y=np.exp(y-np.max(y)); y=y/y.sum()
        i=int(np.argmax(y))
        return {"label":labels[i],"confidence":float(y[i])}
    except Exception:
        return None

def analyze(path,crop_name,symptoms=""):
    p=predict(path)
    if p:
        return {"status":"model_connected","predicted_disease":p["label"],"confidence":round(p["confidence"],4),
                "severity":"requires validated threshold","advice":"Confirm the prediction against symptoms and approved local guidance before treatment.",
                "treatment":[],"monitoring":{"days":4,"message":"Upload comparable photos on Days 1–4."}}
    return {"status":"model_not_configured","predicted_disease":None,"confidence":None,"severity":"needs assessment",
            "candidate_diseases":DISEASES.get(crop_name.lower().strip(),[]),
            "advice":"No validated disease model is configured. Do not apply pesticides from an unverified image result. Continue four-day monitoring and seek local agricultural guidance if symptoms spread or worsen.",
            "treatment":[],"monitoring":{"days":4,"message":"Take comparable photos on Days 1–4; escalate if affected area or plant loss increases."}}

def progression(rows):
    days=sorted({r.get("day",r.get("day_number")) if isinstance(r,dict) else r.day_number for r in rows})
    return {"status":"ready_for_review" if len(days)>=4 else "monitoring","days_recorded":days,
            "message":"Four observations recorded for comparison." if len(days)>=4 else f"{len(days)}/4 observations recorded."}
