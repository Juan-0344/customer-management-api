import pandas as pd

def clean_customers(df : pd.DataFrame) -> pd.DataFrame:
    """
    Limpia el DataFrame de clientes:
    - Normaliza nombres de columnas
    - Elimina duplicados
    - Normaliza textos
    - Maneja valores nulos
    - Corrige tipos de datos
    """    
    df = df.copy()

# 1. Normalizar nombres de columnas
    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
        .str.replace(" ", "_")
    )

# 2. Eliminar duplicados
    df = df.drop_duplicates()

#3. Normalizar textos
    text_columns = df.select_dtypes(include="object").columns
    for col in text_columns:
        df[col] = df[col].str.strip().str.lower()

# 4. Manejo de valores nulos (regla de negocio)
    if "email" in df.columns:
        df = df.dropna(subset=["email"])
    
# 5. Corrección de tipos de datos
    if "age" in df.columns:
        df["age"] = pd.to_numeric(df["age"], errors="coerce")
        df = df[df["age"].notna()]
        df = df[df["age"] >= 0]

    if "signup_date" in df.columns:
        df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

    return df