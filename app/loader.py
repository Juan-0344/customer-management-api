import pandas as pd

def load_customers(path: str):
    """Carga el dataset de clientes desde un CSV"""
    try:
        df = pd.read_csv(path)
        return df
    except FileNotFoundError:
        print("❌ Archivo no encontrado")
        return None