"""Question 3 : charger pipeline.bin avec pickle et calculer predict_proba."""

from __future__ import annotations

import hashlib
import pickle
from pathlib import Path

MODEL_PATH = Path(__file__).with_name("pipeline.bin")
EXPECTED_SHA256 = "1646bbdcd38d4f044da6b630c5b332c93a314245a8c21929011c42de51f629f1"

LEAD = {
    "lead_source": "paid_ads",
    "industry": "technology",
    "employment_status": "employed",
    "location": "north_america",
    "number_of_courses_viewed": 2,
    "annual_income": 79276.0,
    "interaction_count": 4,
    "lead_score": 0.41,
}

sha256 = hashlib.sha256(MODEL_PATH.read_bytes()).hexdigest()
assert sha256 == EXPECTED_SHA256, f"Checksum inattendu : {sha256}"

with MODEL_PATH.open("rb") as model_file:
    pipeline = pickle.load(model_file)

probability = float(pipeline.predict_proba([LEAD])[0, 1])
print(f"Probabilité de conversion : {probability:.6f}")
print(f"Arrondie à 3 décimales : {probability:.3f}")
