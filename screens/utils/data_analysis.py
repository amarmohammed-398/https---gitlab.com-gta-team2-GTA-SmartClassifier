import re

def classify_nomination(text):
    tech_keywords = ["AI", "cloud", "engineering", "data", "automation", "cyber", "architecture", "technology"]
    return "GTA" if any(word.lower() in text.lower() for word in tech_keywords) else "EAA"

def score_nomination(text, clarity_weight, evidence_weight, alignment_weight, originality_weight, total_weight):
    clarity = 1 if len(text.split()) > 30 else 0
    evidence = 1 if re.search(r"\d{3,}", text) else 0
    alignment = 1 if any(word in text.lower() for word in ["customer", "risk", "efficiency", "diversity", "project"]) else 0
    originality = 1 if len(set(text.lower().split())) / (len(text.split()) + 1) > 0.5 else 0
    score = (
        clarity * clarity_weight +
        evidence * evidence_weight +
        alignment * alignment_weight +
        originality * originality_weight
    ) / total_weight
    return round(score * 100, 2)
