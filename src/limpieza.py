import pandas as pd
import numpy as np


def limpiar_deportistas(df):
    df.columns = df.columns.str.lower().str.replace(' ', '_')

    deporte_map = {
        'fútbol': 'Futbol', 'futbol': 'Futbol', 'FUTBOL': 'Futbol',
        'atletismo': 'Atletismo', 'Atletismo': 'Atletismo', 'ATLETISMO': 'Atletismo',
        'natacion': 'Natacion', 'natación': 'Natacion', 'Natacion': 'Natacion',
        'NATACIÓN': 'Natacion', 'nataci\xc3\xb3n': 'Natacion', 'nataci\xc3\xb3': 'Natacion',
        'tenis': 'Tenis', 'tennis': 'Tenis', 'Tenis': 'Tenis', 'TENIS': 'Tenis',
        'baloncesto': 'Baloncesto', 'Baloncesto': 'Baloncesto', 'BALONCESTO': 'Baloncesto',
        'voleibol': 'Voleibol', 'Voleibol': 'Voleibol', 'VOLEIBOL': 'Voleibol',
        'volleyball': 'Voleibol', 'Volleyball': 'Voleibol',
        'ciclismo': 'Ciclismo', 'Ciclismo': 'Ciclismo', 'CICLISMO': 'Ciclismo',
        'rugby': 'Rugby', 'Rugby': 'Rugby', 'RUGBY': 'Rugby',
        'boxeo': 'Boxeo', 'Boxeo': 'Boxeo', 'BOXEO': 'Boxeo',
        'basketball': 'Baloncesto', 'Basketball': 'Baloncesto',
    }

    df['deporte'] = df['deporte'].astype(str).str.strip().str.lower()
    df['deporte'] = df['deporte'].apply(lambda x: deporte_map.get(x, x.title()))

    df['peso_kg'] = df['peso_kg'].astype(str).str.replace(',', '.').str.replace('"', '').str.strip()
    df['peso_kg'] = pd.to_numeric(df['peso_kg'], errors='coerce')

    numeric_cols = [
        'edad',
        'altura_cm',
        'frecuencia_cardiaca_bpm',
        'horas_entrenamiento_semana',
        'rendimiento_score',
    ]
    for col in numeric_cols:
        if col in df.columns:
            if col == 'horas_entrenamiento_semana':
                df[col] = df[col].astype(str).str.replace(',', '.').str.replace('"', '').str.strip()
            df[col] = pd.to_numeric(df[col], errors='coerce')

    df = df.drop_duplicates()

    for col in ['peso_kg', 'horas_entrenamiento_semana']:
        if col in df.columns:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)
            iqr = q3 - q1
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr
            df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]

    for col in [
        'edad',
        'peso_kg',
        'altura_cm',
        'frecuencia_cardiaca_bpm',
        'horas_entrenamiento_semana',
        'rendimiento_score',
    ]:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].mean())

    if 'posicion' in df.columns:
        df['posicion'] = df['posicion'].fillna('No especificada')

    return df
