import pandas as pd ## la libreria più famosa serve per manipolare i dati in Python, in particolare per leggere e scrivere file CSV e fare analisi statistiche

METRICS = ("rpm", "boost_kpa") ##sono le metriche che verrano usate


def load_session(path): ## va ad aprire il file salvato e lo carica
    return pd.read_csv(path) ## legge il file CSV e lo carica in un dataframe pandas


def summary(df): ## prende il dataframe e restituisce un altro dataframe con le statistiche di base (media, minimo, massimo) per le metriche specificate
    cols = [    
            c for c in METRICS  ## for each dice: "salva c per ogni c in Metrics se c esite nelle colonne" 
                if c in df.columns]
    
    return df[cols].agg(["mean", "min", "max"]) ## .agg serve per aggregare i dati e calcolare le statistische


