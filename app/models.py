import joblib
from pathlib import Path

POLY_MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "polynomial_reg"
    / "polyreg_model.pkl"
)


def load_poly_reg():
    return joblib.load(POLY_MODEL_PATH)
