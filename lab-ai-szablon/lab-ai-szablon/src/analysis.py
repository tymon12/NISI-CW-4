"""
Analiza danych - OSOBA B.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""


def srednie_hr(df):
    """Zwraca srednia wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: srednie tetno w bpm.
    """
    if "HR (bpm)" not in df.columns:
        raise ValueError("Brak kolumny 'HR (bpm)'")
    return float(df["HR (bpm)"].mean())


def maks_hr(df):
    """Zwraca maksymalna wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: maksymalne tetno w bpm.
    """
    if "HR (bpm)" not in df.columns:
        raise ValueError("Brak kolumny 'HR (bpm)'")
    return float(df["HR (bpm)"].max())
