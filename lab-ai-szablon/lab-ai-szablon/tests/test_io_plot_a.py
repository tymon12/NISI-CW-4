import math

from src.io_plot import rysuj_wykres, wczytaj_dane


def test_wczytuje_prawdziwe_dane_z_wlasnego_csv(tmp_path):
    sciezka = tmp_path / "dane_hr.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,72\n"
        "1,80\n"
        "2,\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(sciezka)

    assert list(df.columns) == ["czas (s)", "HR (bpm)"]
    assert df["czas (s)"].tolist() == [0, 1, 2]
    assert df["HR (bpm)"].iloc[:2].tolist() == [72, 80]
    assert math.isnan(df["HR (bpm)"].iloc[2])


def test_czysci_zera_i_wartosci_poza_przedzialem(tmp_path):
    sciezka = tmp_path / "nieprawidlowe_hr.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,0\n"
        "1,243\n"
        "2,247\n"
        "3,75\n",
        encoding="utf-8",
    )

    df = wczytaj_dane(sciezka)

    assert df["HR (bpm)"].iloc[:3].isna().tolist() == [True, True, True]
    assert df["HR (bpm)"].iloc[3] == 75


def test_zapisuje_wykres_png_i_zwraca_sciezke(tmp_path):
    sciezka = tmp_path / "dane_hr.csv"
    sciezka.write_text(
        "czas (s),HR (bpm)\n"
        "0,72\n"
        "1,80\n",
        encoding="utf-8",
    )
    df = wczytaj_dane(sciezka)
    plik_wykresu = tmp_path / "wykres_hr.png"

    zwrocona_sciezka = rysuj_wykres(df, plik_wykresu)

    assert zwrocona_sciezka == plik_wykresu
    assert plik_wykresu.is_file()
