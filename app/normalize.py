def normalize_text(s: str) -> str:
    """
    Normalisasi minimal untuk menjaga offset stabil:
    - lower() saja (panjang string tidak berubah)
    """
    return (s or "").lower()
