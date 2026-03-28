import pandas as pd

def resumen_datos(df):

    total_deportistas = len(df)
    promedio_rendimiento = df['rendimiento_score'].mean() if 'rendimiento_score' in df.columns else None
    promedio_edad = df['edad'].mean() if 'edad' in df.columns else None
    
    return {
        'total_deportistas': total_deportistas,
        'promedio_rendimiento': promedio_rendimiento,
        'promedio_edad': promedio_edad
    }

def promedio_por_deporte(df):

    if 'deporte' in df.columns and 'rendimiento_score' in df.columns:
        resultado = df.groupby('deporte')['rendimiento_score'].mean().reset_index()
        resultado.columns = ['deporte', 'rendimiento_promedio']
        return resultado
    else:
        return pd.DataFrame()

def deportistas_destacados(df, umbral=7.0):

    if 'rendimiento_score' in df.columns:
        return df[df['rendimiento_score'] > umbral].copy()
    else:
        return pd.DataFrame()