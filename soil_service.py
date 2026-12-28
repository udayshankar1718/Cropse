import os,re
from pathlib import Path

def ocr(image_path):
    if Path(image_path).suffix.lower()==".pdf":
        try:
            from pypdf import PdfReader
            reader=PdfReader(image_path)
            return "\n".join((page.extract_text() or "") for page in reader.pages[:10])
        except Exception:
            return ""
    try:
        import pytesseract
        from PIL import Image,ImageOps,ImageEnhance
        cmd=os.getenv("CROPSE_TESSERACT_CMD")
        if cmd: pytesseract.pytesseract.tesseract_cmd=cmd
        img=Image.open(image_path).convert("L")
        img=ImageOps.autocontrast(img)
        img=ImageEnhance.Contrast(img).enhance(1.5)
        return pytesseract.image_to_string(img,config="--psm 6")
    except Exception:
        return ""

def parse(text):
    out={}
    patterns={
      "ph":[r"\bp\s*h\b",r"\bph\b"],"nitrogen":[r"\bnitrogen\b"],
      "phosphorus":[r"\bphosphorus\b"],"potassium":[r"\bpotassium\b"],
      "organic_carbon":[r"organic\s+carbon"],"sulphur":[r"\bsulphur\b",r"\bsulfur\b"],
      "zinc":[r"\bzinc\b"],"iron":[r"\biron\b"],"boron":[r"\bboron\b"]
    }
    for k,ps in patterns.items():
        for p in ps:
            m=re.search(p+r"\s*[:=\-]?\s*([0-9]+(?:\.[0-9]+)?)",text,re.I)
            if m:
                out[k]=float(m.group(1));break
    return out

def analyze(path,target_crop=""):
    text=ocr(path); values=parse(text)
    return {"status":"values_extracted_manual_review_required" if values else "manual_review_required","ocr_text":text[:12000],"soil_values":values,"unavailable_values":[k for k in ["ph","nitrogen","phosphorus","potassium","organic_carbon","sulphur","zinc","iron","boron"] if k not in values],"suitable_crops":[],"soil_improvement":[],"decision_limits":["OCR extraction can misread a soil card; compare each value with the original report.","No crop suitability score or amendment dose is produced because validated regional thresholds and full plot context are not available."]}
