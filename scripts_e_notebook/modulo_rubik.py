"""Modulo contentente codice che viene utilizzato nei vari script e notebook."""

from datetime import datetime
from time import time
from random import choice, shuffle
from colorama import Fore, Style
import pandas
import seaborn as sns
from matplotlib import pyplot as plt
from pyfiglet import Figlet


lista_tipi_cubo_piccoli = ["2x2x2", "3x3x3",  "mirror"]
lista_dodecaedri = ["kilominx", "megaminx"]
movimenti_square_1 = [1,2,3,4,5,6,-1,-2,-3,-4,-5,-6]
movimenti_skewb = [["U", "U'"], ["L", "L'"], ["R", "R'"], ["B", "B'"]]
movimenti_pyraminx = [["U", "U'"], ["L", "L'"], ["R", "R'"], ["F", "F'"]]
movimenti_dodecaedro = [["U", "U'", "U2"], ["L", "L'", "L2"], ["R", "R'", "R2"],
                        ["F", "F'", "F2"], ["B", "B'", "B2"], ["BL", "BL'", "BL2"],
                        ["BR", "BR'", "BR2"], ["W", "W'", "W2"], ["E", "E'", "E2"]]
movimenti_cubi_piccoli = [["U", "U'", "U2"], ["D", "D'", "D2"],
                          ["L", "L'", "L2"], ["R", "R'", "R2"],
                          ["B", "B'", "B2"], ["F", "F'", "F2"]]
movimenti_cubi_grandi = [["U", "U'", "u", "u'", "U2", "u2", "Uu2"],
                         ["D", "D'", "d", "d'", "D2", "d2", "Dd2"],
                         ["L", "L'", "l", "l'", "L2", "l2", "Ll2"],
                         ["R", "R'", "r", "r'", "R2", "r2", "Rr2"],
                         ["B", "B'", "b", "b'", "B2", "b2", "Bb2"],
                         ["F", "F'", "f", "f'", "F2", "f2", "Ff2"],
                         ["M", "M'", "m", "m'", "M2", "m2", "Mm2"],
                         ["S", "S'", "s", "s'", "S2", "s2", "Ss2"],
                         ["E", "E'", "e", "e'", "E2", "e2", "Ee2"]]
GIALLO = "#ffbf57"
ROSSO = "#d21518"
VERDE = "#73b06a"
AZZURRO = "#0caaf6"
GRIGIO = "#838d99"
TURCHESE = "#479fa6"
MARRONE = "#9f552d"


mesi_ordinati = [
            "Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno",
            "Luglio", "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"
            ]


def mostra_titolo():
    """Mostra il titolo del progetto sul terminale."""

    titolo = Figlet(font="speed") # http://www.figlet.org/examples.html
    print(titolo.renderText("Timer cubo di Rubik"))


def genera_movimenti_casuali(lista_movimenti:list):
    """Genera una lista di movimenti casuali da fare per mischiare il cubo prima di risolverlo.

    Params:
        lista_movimenti (list): Lista di liste contententi tutti i movimenti.

    Returns:
        None.
    
    """
    lista_movimenti_casuali = []

    for _ in range(2):
        lista_movimenti_casuali_a = []
        lista_movimenti_casuali_b = []
        lista_movimenti_casuali_c = []

        for movimento in lista_movimenti:
            lista_movimenti_casuali_a.append(choice(movimento))
            lista_movimenti_casuali_b.append(choice(movimento))
            lista_movimenti_casuali_c.append(choice(movimento))

        shuffle(lista_movimenti_casuali_a)
        shuffle(lista_movimenti_casuali_b)
        shuffle(lista_movimenti_casuali_c)

        if lista_movimenti_casuali_a[-1].startswith(lista_movimenti_casuali_b[0][0]):
            lista_movimenti_casuali_a.pop()
        if lista_movimenti_casuali_b[-1].startswith(lista_movimenti_casuali_c[0][0]):
            lista_movimenti_casuali_b.pop()

        lista_movimenti_casuali = lista_movimenti_casuali + lista_movimenti_casuali_a +\
        lista_movimenti_casuali_b + lista_movimenti_casuali_c

    print("Movimenti casuali suggeriti per mischiare il cubo:\n", *lista_movimenti_casuali)
    print()


def conversione_secondi(secondi: int) -> tuple:
    """Converte i secondi in minuti e secondi.
    
    Params:
        secondi (int): Numero di secondi da convertire.

    Returns:
        minuti, sec (tuple): Restituisce una tuple composta da minuti e secondi.
    """
    minuti, sec = divmod(secondi, 60)
    minuti = int(minuti)
    sec = round(number=sec, ndigits=2)
    return minuti, sec


def ricerca_record(cubo:str) -> int:
    """Ricerca il record attuale nel database.

    Params:
        cubo (str): Tipo di cubo.

    Returns:
        tempo_record (int): Restituisce il tempo record.
    """
    df = pandas.read_csv("../database.csv", sep="\t")
    if len(df[df["Cubo"] == cubo]) != 0:
        record_risoluzione = df[df["Cubo"] == cubo].min()
        tempo_record = record_risoluzione["Secondi"]
        return tempo_record
    else:
        return 0


def controllo_nuovo_record(tempo_impiegato:int, cubo:str) -> None:
    """Controlla se il record è stato battuto.

    Params:
        tempo_impiegato (int): Tempo impiegato in secondi.
        cubo (str): Tipo di cubo.

    Returns:
        Stampa informazioni sul record.
    """
    mio_record = ricerca_record(cubo)
    if tempo_impiegato < mio_record:
        record_min, record_sec = conversione_secondi(mio_record)
        minuti_attuali, secondi_attuali = conversione_secondi(tempo_impiegato)
        print(Fore.GREEN + "Nuovo record personale!")

        if record_min-minuti_attuali == 0:
            print(Fore.GREEN + f"Ci hai impiegato {abs(round(number=record_sec-secondi_attuali, ndigits=2))} secondi in meno rispetto al record precedente")
        elif record_min-minuti_attuali == 1:
            print(Fore.GREEN + f"Ci hai impiegato 1 "
                  f"minuto e {abs(round(number=record_sec-secondi_attuali, ndigits=2))} secondi in meno rispetto al record precedente")
        else:
            print(Fore.GREEN + f"Ci hai impiegato {record_min-minuti_attuali} "
                  f"minuti e {abs(round(number=record_sec-secondi_attuali, ndigits=2))} secondi in meno rispetto al record precedente")
        print(Style.RESET_ALL)


def mostra_tempo_attuale(minuti:int, secondi:int) -> None:
    """Mostra il tempo di risoluzione attuale impiegato.

    Params:
        minuti (int): Minuti impiegati.
        secondi (int): Secondi impiegati.

    Returns:
        None.
    """
    if minuti == 0:
        print(Fore.CYAN + f"Tempo impiegato: {secondi} secondi" + Style.RESET_ALL)
    elif minuti == 1:
        print(Fore.CYAN + f"Tempo impiegato: 1 minuto e {secondi} secondi" + Style.RESET_ALL)
    else:
        print(Fore.CYAN + f"Tempo impiegato: {minuti} minuti e {secondi} secondi" + Style.RESET_ALL)


def calcolo_tempo(cubo:str) -> tuple:
    """Calcola il tempo impiegato.

    Params:
        cubo (str): Tipo di cubo.

    Returns:
        tempo_impiegato, cubo (tuple): Stampa informazioni e restiruisce una tuple
        con il tempo impiegato e il tipo di cubo.
    """
    input("Premi invio per iniziare: ")
    print("Timer avviato!")
    finito = False
    tempo_parziale = 0

    while finito is False:
        ora_iniziale = time()
        stop = input("Digita 'p' e premi invio per mettere in pausa o premi invio per terminare: ")
        if stop == "p":
            ora_finale = time()
            tempo_parziale = round(number=tempo_parziale + ora_finale - ora_iniziale, ndigits=2)
            minuti, secondi = conversione_secondi(tempo_parziale)
            if minuti == 0:
                print(f"In pausa... Tempo impiegato fino ad ora: {secondi} secondi")
            elif minuti == 1:
                print(f"In pausa... Tempo impiegato fino ad ora: 1 minuto e {secondi} secondi")
            else:
                print(f"In pausa... Tempo impiegato fino ad ora: {minuti} minuti e {secondi} secondi")
            input("Premi invio per continuare: ")
            print("Timer riavviato!")
        else:
            finito = True

    ora_finale = time()
    tempo_impiegato = round(number=ora_finale - ora_iniziale, ndigits=2) + tempo_parziale
    print("Fine!\n")
    minuti, secondi = conversione_secondi(tempo_impiegato)
    mostra_tempo_attuale(minuti, secondi)

    return tempo_impiegato, cubo


def salvataggio_dati(tempo:int, cubo:str) -> None:
    """Salva il tempo di risoluzione nel database.

    Params:
        tempo (int): Tempo impiegato.
        cubo (str): Tipo di cubo.

    Returns:
        Salva i dati in un file csv.
    """
    data = datetime.now().date()
    with open(file="../database.csv", mode="a", encoding="utf-8") as db_file:
        db_file.write(f"{data}\t{tempo}\t{cubo}\n")


def calcolo_media_assoluta(cubo:str) -> str:
    """Calcola il tempo medio di tutte le risoluzioni.

    Params:
        cubo (str): Tipo di cubo.

    Returns:
        media_in_minuti_formattata (str): Media in minuti formattata.
    """
    df = pandas.read_csv("../database.csv", sep="\t")
    if len(df[df["Cubo"] == cubo]) != 0:
        media_df = df[df["Cubo"] == cubo]
        media = media_df["Secondi"].mean()
        media = round(number=media, ndigits=2)
        media_in_minuti = conversione_secondi(media)
        media_in_minuti_formattata = (media_in_minuti[0], str(media_in_minuti[1]))
        if media_in_minuti_formattata[0] == 0:
            media_in_minuti_formattata = f"{media_in_minuti[1]} secondi"
        elif media_in_minuti_formattata[0] == 1:
            media_in_minuti_formattata = f"{media_in_minuti[0]} minuto e {media_in_minuti[1]} secondi"
        else:
            media_in_minuti_formattata = f"{media_in_minuti[0]} minuti e {media_in_minuti[1]} secondi"
        return media_in_minuti_formattata
    else:
        return "Nessuna"


def diff_media_tempo_attuale(cubo:str, tempo_impiegato:int) -> None:
    """Calcola la differenza del tempo medio di risoluzione e il tempo di risoluzione attuale.

    Params:
        cubo (str): Tipo di cubo.
        tempo_impiegato (int): Tempo impiegato.

    Returns:
        Mostra informazioni sul terminale.
    """
    df = pandas.read_csv("../database.csv", sep="\t")
    if len(df[df["Cubo"] == cubo]) != 0:
        media_df = df[df["Cubo"] == cubo]
        media = media_df["Secondi"].mean()
        media = round(number=media, ndigits=2)
        piu_o_meno = ""
        differenza_di_tempo = abs(round(number=media-tempo_impiegato, ndigits=2))
        if tempo_impiegato < media:
            piu_o_meno = "meno"
        elif tempo_impiegato > differenza_di_tempo:
            piu_o_meno = "più"
        else:
            print("Ci hai impiegato come al solito")

        if piu_o_meno != "":
            minuti, secondi = conversione_secondi(differenza_di_tempo)
            if minuti == 0:
                print(f"Ci hai impiegato {secondi} secondi in {piu_o_meno} rispetto alla media assoluta")
            elif minuti == 1:
                print(f"Ci hai impiegato {minuti} minuto e {secondi} secondi in {piu_o_meno} rispetto alla media assoluta")
            else:
                print(f"Ci hai impiegato {minuti} minuti e {secondi} secondi in {piu_o_meno} rispetto alla media assoluta")


def diff_record_tempo_attuale(record:int, tempo_impiegato:int) -> None:
    """Calcola la differenza di tempo tra il record personale e il tempo di risoluzione attuale.
    
    Params:
        record (int): Record attuale.
        tempo_impiegato (int): Tempo impiegato.

    Returns:
        Mostra informazioni sul terminale.
    """
    if record != 0:
        if tempo_impiegato > record:
            differenza_di_tempo = tempo_impiegato-record
            if differenza_di_tempo >= 60:
                minuti, secondi = conversione_secondi(differenza_di_tempo)
                if minuti == 0:
                    print(f"Ci hai impiegato {secondi} secondi in più rispetto al record")
                elif minuti == 1:
                    print(f"Ci hai impiegato {minuti} minuto e {secondi} secondi in più rispetto al record")
                else:
                    print(f"Ci hai impiegato {minuti} minuti e {secondi} secondi in più rispetto al record")
            else:
                print(f"Ci hai impiegato {round(number=differenza_di_tempo, ndigits=2)} secondi in più rispetto al record")
        elif tempo_impiegato == record:
            print("Hai eguagliato il tuo record")
        else:
            pass # Informazioni sul record in questo caso verrano date dalla funzione controllo_nuovo_record()


def media_ultime_tot_risoluzioni(cubo:str, num_ultime_risoluzioni: int) -> None:
    """Calcola la media delle ultime 5 risoluzioni per un determinato tipo di cubo.
    
    Params:
        cubo (str): Tipo di cubo.
        num_ultime_risoluzioni (int): Numero delle ultime risoluzioni.

    Returns:
        Mostra informazioni sul terminale.
    """
    df = pandas.read_csv("../database.csv", sep="\t")
    if len(df[df["Cubo"] == cubo]) >= num_ultime_risoluzioni:
        ultime_risoluzioni = df[df["Cubo"] == cubo].tail(num_ultime_risoluzioni)["Secondi"]
        media_soluzioni = round(number=ultime_risoluzioni.mean(), ndigits=2)
        minuti, secondi = conversione_secondi(media_soluzioni)
        if minuti == 0:
            print(f"Media delle ultime {num_ultime_risoluzioni} risoluzioni: {secondi} secondi")
        elif minuti == 1:
            print(f"Media delle ultime {num_ultime_risoluzioni} risoluzioni: {minuti} minuto e {secondi} secondi")
        else:
            print(f"Media delle ultime {num_ultime_risoluzioni} risoluzioni: {minuti} minuti e {secondi} secondi")


def aggiunta_colonne_data(df_cubo:pandas.DataFrame) -> pandas.DataFrame:
    """Aggiunge colonne 'Anno' 'Mese' e 'Giorno" al DataFrame e riordina le colonne.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        df_cubo (pandas.DataFrame): DataFrame aggiornato.
    """
    df_cubo = df_cubo.assign(Anno=df_cubo["Data"].dt.year)
    df_cubo = df_cubo.assign(Mese=df_cubo["Data"].dt.month)
    df_cubo = df_cubo.assign(Giorno=df_cubo["Data"].dt.day)
    df_cubo = df_cubo[["Data", "Anno", "Mese", "Giorno", "Secondi", "Tempo", "Cubo"]] # Riordinamento colonne
    df_cubo = df_cubo.rename(columns={"Data":"Data completa"}) # Cambio nome colonna Data
    df_cubo["Mese"] = df_cubo["Mese"].replace({1:"Gennaio",
                                    2:"Febbraio",
                                    3:"Marzo",
                                    4:"Aprile",
                                    5:"Maggio",
                                    6:"Giugno",
                                    7:"Luglio",
                                    8:"Agosto",
                                    9:"Settembre",
                                    10:"Ottobre",
                                    11:"Novembre",
                                    12:"Dicembre"
                                    })
    return df_cubo


def aggiunta_colonne_giorni_settimana(df_cubo:pandas.DataFrame) -> pandas.DataFrame:
    """Aggiunge colonne 'Giorno_settimana' e 'Tipo_giorno" al DataFrame.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        df_cubo (pandas.DataFrame): DataFrame aggiornato.
    """
    df_cubo = df_cubo.assign(Giorno_settimana=df_cubo["Data completa"].dt.day_name())
    df_cubo["Giorno_settimana"] = df_cubo["Giorno_settimana"].replace(
        {
            "Monday":"Lunedì",
            "Tuesday":"Martedì",
            "Wednesday":"Mercoledì",
            "Thursday":"Giovedì",
            "Friday":"Venerdì",
            "Saturday":"Sabato",
            "Sunday":"Domenica",
        }
    )

    def fine_settimana(giorni):
        return giorni.apply(
            lambda giorno: "Fine settimana" if giorno in ("Sabato", "Domenica")
            else "Giorno lavorativo")

    df_cubo = df_cubo.assign(Tipo_giorno=fine_settimana(df_cubo["Giorno_settimana"]))
    return df_cubo


def mostra_record(cubo:str) -> str:
    """Mostra le informazioni riguardanti il record personale sul terminale.

    Params:
        cubo (str): Tipo di cubo.

    Returns:
        record_personale (str): Mostra informazioni sul terminale.
    """
    record_personale = ricerca_record(cubo)
    if record_personale != 0:
        minuti, secondi = conversione_secondi(record_personale)
        if minuti == 0:
            print(f"Risoluzione più veloce: {secondi} secondi")
        elif minuti == 1:
            print(f"Risoluzione più veloce: {minuti} minuto e {secondi} secondi")
        else:
            print(f"Risoluzione più veloce: {minuti} minuti e {secondi} secondi")
    else:
        print("Nessun record impostato al momento")
    return record_personale


def mischiare_square_1():
    """Genera una sequenza di movimenti casuali per mischiare il cubo square-1"""
    for _ in range(20):
        print("(" + str(choice(movimenti_square_1)) + "," + str(choice(movimenti_square_1)) + ")" + "/", end=" ")
    print()


def selezione_cubo(cubo:str):
    """Esegue una delle varie funzioni per mischiare il cubo in base al cubo inserito
    
    Params:
        cubo (str): Tipo di cubo.
    
    Returns:
        None.
    """
    if cubo == "skewb":
        genera_movimenti_casuali(lista_movimenti=movimenti_skewb)
    elif cubo == "square-1":
        mischiare_square_1()
    elif cubo == "pyraminx":
        genera_movimenti_casuali(lista_movimenti=movimenti_pyraminx)
    elif cubo in lista_dodecaedri:
        genera_movimenti_casuali(lista_movimenti=movimenti_dodecaedro)
    elif cubo in lista_tipi_cubo_piccoli:
        genera_movimenti_casuali(lista_movimenti=movimenti_cubi_piccoli)
    else:
        genera_movimenti_casuali(lista_movimenti=movimenti_cubi_grandi)


def grafico_medie_mensili(df_cubo: pandas.DataFrame, anno: int) -> None:
    """Crea un grafico con il tempo medio mensile delle soluzioni per un determinato tipo di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        anno (int): Anno per cui calcolare le medie mensili.
        
    Returns:
        None.
    """
    anni = df_cubo["Anno"].values
    if anno in anni:
        dati_per_grafico = df_cubo[df_cubo["Anno"]==anno].groupby(by=["Mese"], sort=False)["Secondi"].mean()
        grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), color=AZZURRO)
        plt.title(label=f"Tempo medio mensile delle risoluzioni nel {anno}", fontweight="bold")
        plt.ylabel(ylabel="Secondi", fontweight="bold")
        plt.xlabel(xlabel="Mese", fontweight="bold")
        plt.xticks(rotation=0)
        for la_barra in grafico.containers:
            grafico.bar_label(container=la_barra, labels=dati_per_grafico.values.round(2), label_type='center')
        plt.show()
    else:
        print("Nessuna risoluzione presente per l'anno specificato")


def mostra_record_mensili(df_cubo: pandas.DataFrame, anno: int):
    """Mostra i tempi record mensili delle soluzioni per un determinato tipo di cubo e anno.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        anno (int): Anno per cui calcolare i record mensili.
        
    Returns:
        None.
    """
    anni = df_cubo["Anno"].values
    if anno in anni:
        df_records = df_cubo[df_cubo["Anno"]==anno].groupby(by=["Mese"], sort=False)["Secondi"].min()
        df_records = pandas.DataFrame(df_records)
        df_records.insert(loc=1, column="Tempo", value=df_records["Secondi"].apply(conversione_secondi))
        df_records['Tempo'] = df_records['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
        print("Record stabiliti ogni mese\n")
        print(df_records)
    else:
        print("Nessuna risoluzione presente per l'anno specificato")


def grafico_record_mensili(df_cubo: pandas.DataFrame, anno: int) -> None:
    """Crea un grafico con i tempi record mensili delle soluzioni per un determinato tipo di cubo e anno.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        anno (int): Anno per cui calcolare i record mensili.
        
    Returns:
        None.
    """
    anni = df_cubo["Anno"].values
    if anno in anni:
        dati_per_grafico = df_cubo[df_cubo["Anno"]==anno].groupby(by=["Mese"], sort=False)["Secondi"].min()
        grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), color=VERDE)
        plt.title(label=f"Tempo record mensile delle risoluzioni nel {anno}", fontweight="bold")
        plt.ylabel(ylabel="Secondi", fontweight="bold")
        plt.xlabel(xlabel="Mese", fontweight="bold")
        plt.xticks(rotation=0)
        for la_barra in grafico.containers:
            grafico.bar_label(container=la_barra, labels=dati_per_grafico.values.round(2), label_type='center')
        plt.show()
    else:
        print("Nessuna risoluzione presente per l'anno specificato")


def calcola_record_mensili_tutti_anni(df_cubo: pandas.DataFrame) -> None:
    """Calcola i record stabiliti ogni anno.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    anni = set(df_cubo["Anno"].values)
    if len(anni) > 1:
        df_pivot = df_cubo.pivot_table(
            index="Mese",
            columns="Anno",
            values="Secondi",
            aggfunc="min",
            sort=False,
        )
        df_pivot = df_pivot.reindex(mesi_ordinati)
        df_pivot = df_pivot.fillna(value=0)
        print(df_pivot)
    else:
        print("Dati non disponibili. Sono presenti risoluzioni per un solo anno.")



def grafico_record_mensili_tutti_anni(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con i tempi record mensili delle soluzioni nei vari anni.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    anni = set(df_cubo["Anno"].values)
    if len(anni) > 1:
        dati_per_grafico = df_cubo.pivot_table(
            index="Mese",
            columns="Anno",
            values="Secondi",
            aggfunc="min",
            sort=False,
        )
        colori_verdi = ["#1a5c4d", "#307457", "#4b8c5f", "#609d64", "#70ac74"]
        dati_per_grafico = dati_per_grafico.reindex(mesi_ordinati)
        dati_per_grafico.plot(kind="bar", figsize=(12, 6), width=0.8, color=colori_verdi)
        plt.title(label="Tempo record mensile delle risoluzioni nei vari anni", fontweight="bold")
        plt.ylabel(ylabel="Secondi", fontweight="bold")
        plt.xlabel(xlabel="Mese", fontweight="bold")
        plt.xticks(rotation=0)
        plt.grid(axis="y")
        plt.legend(title="Anno")
        plt.tight_layout()
        plt.show()
    else:
        print("Grafico non disponibile. Sono presenti risoluzioni per un solo anno.")


def calcola_medie_mensili_tutti_anni(df_cubo: pandas.DataFrame) -> None:
    """Calcola i tempi medi stabiliti ogni anno.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    anni = set(df_cubo["Anno"].values)
    if len(anni) > 1:
        df_pivot = df_cubo.pivot_table(
            index="Mese",
            columns="Anno",
            values="Secondi",
            aggfunc="mean",
            sort=False,
        )
        df_pivot = df_pivot.reindex(mesi_ordinati)
        df_pivot = df_pivot.fillna(value=0)
        df_pivot = df_pivot.round(2)
        print(df_pivot)
    else:
        print("Dati non disponibili. Sono presenti risoluzioni per un solo anno.")


def grafico_medie_mensili_tutti_anni(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con i tempi medi mensili delle soluzioni nei vari anni.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    anni = set(df_cubo["Anno"].values)
    if len(anni) > 1:
        dati_per_grafico = df_cubo.pivot_table(
            index="Mese",
            columns="Anno",
            values="Secondi",
            aggfunc="mean",
            sort=False,
        )
        colori_blu = ["#10829f", "#1293b3", "#14a3c7", "#43b5d2", "#72c8dd"]
        dati_per_grafico = dati_per_grafico.reindex(mesi_ordinati)
        dati_per_grafico.plot(kind="bar", figsize=(12, 6), width=0.8, color=colori_blu)
        plt.title(label="Tempo medio mensile delle risoluzioni nei vari anni", fontweight="bold")
        plt.ylabel(ylabel="Secondi", fontweight="bold")
        plt.xlabel(xlabel="Mese", fontweight="bold")
        plt.xticks(rotation=0)
        plt.grid(axis="y")
        plt.legend(title="Anno")
        plt.tight_layout()
        plt.show()
    else:
        print("Grafico non disponibile. Sono presenti risoluzioni per un solo anno.")


def calcola_num_risoluz_mensile_tutti_anni(df_cubo: pandas.DataFrame) -> None:
    """Calcola il numero di risoluzioni mensili per ogni anno.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    anni = set(df_cubo["Anno"].values)
    if len(anni) > 1:
        df_pivot = df_cubo.pivot_table(
            index="Mese",
            columns="Anno",
            values="Secondi",
            aggfunc="count",
            sort=False,
        )
        df_pivot = df_pivot.reindex(mesi_ordinati)
        df_pivot = df_pivot.fillna(value=0)
        df_pivot = df_pivot.round().astype(int)
        print(df_pivot)
    else:
        print("Dati non disponibili. Sono presenti risoluzioni per un solo anno.")


def grafico_risoluz_mensile_tutti_anni(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafio con le risoluzioni mensili di ogni anno.

        Params:
            df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

        Returns:
            None.
    """
    anni = set(df_cubo["Anno"].values)
    if len(anni) > 1:
        dati_per_grafico = df_cubo.pivot_table(
            index="Mese",
            columns="Anno",
            values="Secondi",
            aggfunc="count",
            sort=False,
        )
        colori_grigi = ["#848789", "#939698", "#a3a5a7", "#b3b5b6", "#c3c5c5"]
        dati_per_grafico = dati_per_grafico.reindex(mesi_ordinati)
        dati_per_grafico.plot(kind="bar", figsize=(12, 6), width=0.8, color=colori_grigi)
        plt.title(label="Numero delle risoluzioni mensili nei vari anni", fontweight="bold")
        plt.ylabel(ylabel="Secondi", fontweight="bold")
        plt.xlabel(xlabel="Mese", fontweight="bold")
        plt.xticks(rotation=0)
        plt.grid(axis="y")
        plt.legend(title="Anno")
        plt.tight_layout()
        plt.show()
    else:
        print("Grafico non disponibile. Sono presenti risoluzioni per un solo anno.")


def grafico_medie_annuali(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con il tempo medio annuale delle risoluzioni.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    dati_per_grafico = df_cubo.groupby(by=["Anno"])["Secondi"].mean()
    grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), color=AZZURRO, width=0.3)
    plt.title(label="Tempi medi delle risoluzioni annuali", fontweight="bold")
    plt.ylabel(ylabel="Secondi", fontweight="bold")
    plt.xlabel(xlabel="Anno", fontweight="bold")
    plt.xticks(rotation=0)
    for la_barra in grafico.containers:
        grafico.bar_label(container=la_barra, labels=dati_per_grafico.values.round(2), label_type='center')
    plt.show()


def grafico_record_annuali(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con il tempo record annuale delle risoluzioni.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    dati_per_grafico = df_cubo.groupby(by=["Anno"])["Secondi"].min()
    grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), color=VERDE, width=0.3)
    plt.title(label="Tempi record delle risoluzioni annuali", fontweight="bold")
    plt.ylabel(ylabel="Secondi", fontweight="bold")
    plt.xlabel(xlabel="Anno", fontweight="bold")
    plt.xticks(rotation=0)
    for la_barra in grafico.containers:
        grafico.bar_label(container=la_barra, labels=dati_per_grafico.values.round(2), label_type='center')
    plt.show()


def stampa_record_media_massimo(df_cubo: pandas.DataFrame, cubo:int) -> None:
    """Stampa il tempo massimo, medio e minimo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        cubo (str): Tipo di cubo.
        
    Returns:
        None.
    """
    record = ricerca_record(cubo)
    record_min, record_sec = conversione_secondi(record)
    media = df_cubo["Secondi"].mean().round(2)
    media_min, media_sec = conversione_secondi(media)
    tempo_massimo = df_cubo["Secondi"].max().round(2)
    tempo_massimo_min, tempo_massimo_sec = conversione_secondi(tempo_massimo)
    print("Tempo minimo medio e massimo delle risoluzioni:")
    print(f"- Tempo minimo {record_min}:{record_sec}\n",
          f"- Tempo medio {media_min}:{media_sec}\n",
          f"- Tempo massimo {tempo_massimo_min}:{tempo_massimo_sec}")


def grafico_record_media_massimo(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico a barre con tempo record, media e tempo massimo per un determinato tipo di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    plt.figure(figsize=(11,5))
    plt.bar(x=["Tempo minimo", "Tempo medio", "Tempo massimo"],
            height=[ricerca_record(cubo=df_cubo["Cubo"].iloc[0]),
                    df_cubo["Secondi"].mean().round(2),
                    df_cubo["Secondi"].max().round(2)],
            color=[VERDE, AZZURRO, ROSSO],
            width=0.3)
    plt.title("Tempo minimo, medio e massimo", fontweight="bold")
    plt.ylabel("Secondi", fontweight="bold")
    plt.show()


def grafico_risoluz_mensile(df_cubo: pandas.DataFrame, anno: int) -> None:
    """Crea un grafico a barre con il numero di risoluzioni mensili per un determinato tipo di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        anno (int): Anno per cui calcolare il numero di risoluzioni mensili.
        
    Returns:
        None.
    """
    anni = df_cubo["Anno"].values
    if anno in anni:
        dati_per_grafico = df_cubo[df_cubo["Anno"]==anno]["Data completa"].dt.month.value_counts().sort_index()
        grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), color=GRIGIO)
        plt.title(f"Numero risoluzioni mensili del {anno}", fontweight="bold")
        plt.ylabel("Numero risoluzioni", fontweight="bold",)
        plt.xlabel("Mese", fontweight="bold",)
        plt.xticks(rotation=0)
        for la_barra in grafico.containers:
            grafico.bar_label(container=la_barra, labels=dati_per_grafico.values, label_type='center')
        plt.show()
    else:
        print("Nessuna risoluzione presente per l'anno specificato")


def grafico_tutti_record(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con i record per tutti i tipi di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    dati_per_grafico = df_cubo.drop(columns=["Data", "Tempo"]).groupby(by="Cubo").min().sort_values(by="Secondi")
    grafico = dati_per_grafico.plot.bar(figsize=(11,5), color=VERDE)
    plt.title("Soluzioni piu veloci per tipo di cubo", fontweight="bold")
    plt.ylabel("Secondi", fontweight="bold")
    plt.xlabel("Cubi", fontweight="bold")
    plt.xticks(rotation=0)
    for barra in grafico.containers:
        grafico.bar_label(container=barra, labels=dati_per_grafico.values[0], label_type="edge")
    plt.show()


def mostra_tutti_record(df_cubo: pandas.DataFrame) -> None:
    """Mostra i record per tutti i tipi di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    df_records = df_cubo[["Secondi", "Cubo"]].groupby(by="Cubo").min()
    df_records.insert(loc=1, column="Tempo", value=df_records["Secondi"].apply(conversione_secondi))
    df_records['Tempo'] = df_records['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
    print(df_records.sort_values(by="Secondi"))


def calcola_media_risoluzioni(df_cubo: pandas.DataFrame) -> None:
    """Calcola la media dei tempi di risoluzione per tutti i tipi di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    medie_df = df_cubo[["Secondi", "Cubo"]].groupby(by="Cubo").mean().round(2)
    medie_df.insert(loc=1, column="Tempo", value=medie_df["Secondi"].apply(conversione_secondi))
    medie_df['Tempo'] = medie_df['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
    print(medie_df.sort_values(by="Secondi"))


def grafico_media_risoluzioni(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con i tempi medi di risoluzione per tutti i tipi di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    dati_per_grafico = df_cubo[["Secondi", "Cubo"]].groupby(by="Cubo").mean().round(2).sort_values(by="Secondi")
    grafico = dati_per_grafico.plot.bar(figsize=(11,5), color=AZZURRO)
    plt.title("Medie delle soluzioni per tipo di cubo", fontweight="bold")
    plt.ylabel("Secondi", fontweight="bold")
    plt.xlabel("Cubi", fontweight="bold")
    plt.xticks(rotation=0)
    for barra in grafico.containers:
        grafico.bar_label(container=barra, labels=dati_per_grafico.values[0].round(2), label_type="edge")
    plt.show()


def calcola_num_risoluzioni(df_cubo: pandas.DataFrame) -> None:
    """Calcola il numero di risoluzioni per tutti i tipi di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    print(df_cubo["Cubo"].value_counts().sort_values(ascending=False))


def grafico_num_risoluzioni(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con il numero di risoluzioni per tutti i tipi di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    dati_per_grafico = df_cubo["Cubo"].value_counts()
    grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), color=TURCHESE)
    plt.title("Numero di risoluzioni dei diversi cubi", fontweight="bold")
    plt.ylabel("Num di risoluzioni", fontweight="bold")
    plt.xlabel("Cubi", fontweight="bold")
    plt.xticks(rotation=0)
    for barra in grafico.containers:
        grafico.bar_label(container=barra,labels=dati_per_grafico.values, label_type="center")
    plt.show()


def grafico_risoluzioni_recenti(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico con le ultime 10 risoluzioni.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    plt.figure(figsize=(13,5))
    plt.title("Tempi e data delle risoluzioni recenti", fontweight="bold")
    plt.scatter(df_cubo.tail(10)["Data completa"], df_cubo.tail(10)["Secondi"])
    plt.grid(axis="y")
    plt.xticks(rotation=0)
    plt.ylabel("Secondi", fontweight="bold")
    plt.xlabel("Data", fontweight="bold")
    plt.show()


def caricamento_dati(cubo: str) -> pandas.DataFrame:
    """Carica i dati dal database.

    Params:
        cubo (str): Tipo di cubo.
    
    Returns:
        df (pandas.DataFrame): DataFrame.
    """
    df = pandas.read_csv("../database.csv", sep="\t", parse_dates=["Data"])
    if cubo in df["Cubo"].values:
        df = df[df["Cubo"] == cubo]
        df = df.reset_index(drop=True)
        # Inserimento colonna "Tempo" con i secondi convertiti in minuti e secondi
        df.insert(loc=2, column="Tempo", value=df["Secondi"].apply(conversione_secondi))
        df['Tempo'] = df['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
        df = aggiunta_colonne_data(df_cubo=df)
        df = aggiunta_colonne_giorni_settimana(df_cubo=df)
        return df
    else:
        print("Nessuna risoluzione presente per questo cubo")


def caricamento_dati_notebook_generale() -> pandas.DataFrame:
    """Carica i dati di tutti i tipi di cubi dal database.

    Params:
        None.

    Returns:
        df (pandas.DataFrame): DataFrame con i dati caricati dal database.
    """
    df = pandas.read_csv("../database.csv", sep="\t", parse_dates=["Data"])
    # Inserimento colonna "Tempo" con i secondi convertiti in minuti e secondi
    df.insert(loc=2, column="Tempo", value=df["Secondi"].apply(conversione_secondi))
    # Formattazione del tempo in min:sec,millisec
    df['Tempo'] = df['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
    return df


def stampa_record(cubo:str) -> None:
    """Stampa il record del cubo specificato.
    
    Params:
        cubo (str): Tipo di cubo.
    
    Returns:
        None.
    """
    minuti, secondi = conversione_secondi((ricerca_record(cubo)))
    if minuti == 0:
        print(f"Il record attuale è di {secondi} secondi")
    elif minuti == 1 :
        print(f"Il record attuale è di {minuti} minuto e {secondi} secondi")
    else:
        print(f"Il record attuale è di {minuti} minuti e {secondi} secondi")


def medie_risoluzioni_mensili(df_cubo:pandas.DataFrame, anno:int) -> pandas.Series:
    """Stampa i tempi medi di risoluzione mensili del cubo e dell'anno specificato.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        anno (int): Anno per cui calcolare le medie mensili.
    
    Returns:
        None.
    """
    anni = df_cubo["Anno"].values
    if anno in anni:
        df_medie_mensili = df_cubo[df_cubo["Anno"]==anno].groupby(by=["Mese"], sort=False)["Secondi"].mean().round(2)
        df_medie_mensili = pandas.DataFrame(df_medie_mensili)
        df_medie_mensili.insert(loc=1, column="Tempo", value=df_medie_mensili["Secondi"].apply(conversione_secondi))
        df_medie_mensili['Tempo'] = df_medie_mensili['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
        print("Tempi medi delle risoluzioni mensili\n")
        print(df_medie_mensili)
    else:
        print("Nessuna risoluzione presente per l'anno specificato")


def numero_risoluzioni_mensili(df_cubo:pandas.DataFrame, anno:int) -> pandas.Series:
    """Mostra il numero di risoluzioni mensili dell'anno specificato.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        anno (int): Anno.
    
    Returns:
        None.
    """
    anni = df_cubo["Anno"].values
    if anno in anni:
        print(f"Numero di risoluzioni mensili del {anno}\n")
        print(df_cubo[df_cubo["Anno"]==anno]["Mese"].value_counts())
    else:
        print("Nessuna risoluzione presente per l'anno specificato")


def medie_risoluzioni_annuali(df_cubo:pandas.DataFrame):
    """Stampa i tempi medi delle risoluzioni annuali.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
    
    Returns:
        None.
    """
    df_medie_annuali = df_cubo.groupby(by=["Anno"])["Secondi"].mean().round(2)
    df_medie_annuali = pandas.DataFrame(df_medie_annuali)
    df_medie_annuali.insert(loc=1, column="Tempo", value=df_medie_annuali["Secondi"].apply(conversione_secondi))
    df_medie_annuali['Tempo'] = df_medie_annuali['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
    print("Tempi medi delle risoluzioni annuali\n")
    print(df_medie_annuali)


def record_risoluzioni_annuali(df_cubo:pandas.DataFrame):
    """Mostra i tempi record di risoluzione annuali.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
    
    Returns:
        None.
    """
    df_medie_annuali = df_cubo.groupby(by=["Anno"])["Secondi"].min().round(2)
    df_medie_annuali = pandas.DataFrame(df_medie_annuali)
    df_medie_annuali.insert(loc=1, column="Tempo", value=df_medie_annuali["Secondi"].apply(conversione_secondi))
    df_medie_annuali['Tempo'] = df_medie_annuali['Tempo'].apply(lambda x: f"{x[0]}:{x[1]:05.2f}")
    print("Tempi record stabiliti ogni anno\n")
    print(df_medie_annuali)


def grafico_ultime_tot_risoluzioni(df_cubo: pandas.DataFrame, num_ultime_risoluzioni:int = 50) -> None:
    """Crea un grafico con i tempi e la media delle ultime tot risoluzioni.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        num_ultime_risoluzioni (int): Numero delle ultime risoluzioni. 
        Se non specificato, il suo valore predefinito è 50.

    Returns:
        None.
    """
    df_cubo = df_cubo.tail(num_ultime_risoluzioni)
    media = df_cubo["Secondi"].mean().round(2)

    plt.figure(figsize=(13,5))
    plt.title(f"Tempi delle ultime {num_ultime_risoluzioni} risoluzioni", fontweight="bold")
    plt.scatter(df_cubo.index, df_cubo["Secondi"])
    plt.plot(df_cubo.index, df_cubo["Secondi"])
    plt.axhline(y=media, color="purple", label="Media")
    plt.grid(axis="y")
    plt.xticks(rotation=0)
    plt.ylabel("Secondi", fontweight="bold")
    plt.xlabel("Numero risoluzione", fontweight="bold")
    plt.legend()
    plt.show()

    minuti, secondi = conversione_secondi(media)
    print(f"Tempo medio: {minuti}:{secondi}")


def classifica_migliori_soluzioni(df_cubo: pandas.DataFrame) -> None:
    """Mostra informazioni sui tempi delle 10 risoluzioni migliori.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    print("Classifica delle 10 risoluzioni più veloci\n")
    df_top_10 = df_cubo.sort_values(by="Secondi", ascending=True).head(10).reset_index(drop=True)
    df_top_10.insert(loc=6,
                     column="Differenza secondi",
                     value=pandas.DataFrame.diff(df_top_10["Secondi"]))
    df_top_10["Differenza secondi"] = df_top_10["Differenza secondi"].fillna(value=0)
    df_top_10.drop(columns=["Cubo"], inplace=True)
    print(df_top_10[["Data completa", "Secondi", "Tempo", "Differenza secondi"]])


def numero_risoluzioni_annuali(df_cubo:pandas.DataFrame) -> pandas.Series:
    """Mostra il numero di risoluzioni annuali dell'anno specificato.

    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
    
    Returns:
        None.
    """
    print("Numero di risoluzioni annuali\n")
    print(df_cubo["Anno"].value_counts().sort_values())


def grafico_risoluz_annuali(df_cubo: pandas.DataFrame) -> None:
    """Crea un grafico a barre con il numero di risoluzioni annuali per un determinato tipo di cubo.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    dati_per_grafico = df_cubo["Anno"].value_counts().sort_index()
    grafico = dati_per_grafico.plot(kind="bar", figsize=(11,5), width=0.3, color=GIALLO)
    plt.title("Numero risoluzioni annuali", fontweight="bold")
    plt.ylabel("Numero risoluzioni", fontweight="bold",)
    plt.xlabel("Anno", fontweight="bold",)
    plt.xticks(rotation=0)
    for la_barra in grafico.containers:
        grafico.bar_label(container=la_barra, labels=dati_per_grafico.values, label_type='center')
    plt.show()


def grafico_tutte_risoluzioni(df: pandas.DataFrame) -> None:
    """Crea un grafico con i dati di tutte le risoluzioni di ogni tipo di cubo.

    Params:
        df (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    plt.figure(figsize=(13,5))

    for il_cubo in df["Cubo"].unique():
        plt.scatter(df[df["Cubo"] == il_cubo].index,
                    df[df["Cubo"] == il_cubo]["Secondi"],
                    label=il_cubo)

    plt.title("Tempi delle risoluzioni di tutti i tipi di cubi", fontweight="bold")
    plt.grid(axis="y")
    plt.ylabel("Secondi", fontweight="bold")
    plt.xlabel("Numero risoluzione", fontweight="bold")
    plt.legend()
    plt.show()


def grafico_concentrazione_dati(df: pandas.DataFrame) -> None:
    """Crea un grafico con la concentrazione dei dati di tutte le risoluzioni.

    Params:
        df (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        None.
    """
    plt.figure(figsize=(11,5))
    plt.title("Concetrazione dei dati di tutte le risoluzioni")
    sns.scatterplot(data=df, x=df.index, y="Secondi", color="#8a6a5a")
    sns.rugplot(data=df,
                x=df.index,
                y="Secondi",
                color="#3e302c")
    plt.xlabel("Numero risoluzione")
    plt.show()


def calcolo_correlazione(df: pandas.DataFrame) -> float:
    """Calcola il coefficente di correlazione

    Params:
        df (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        
    Returns:
        Coefficente (float): Coefficente di correlazione.
    """
    indici = pandas.Series(df.index.to_list())
    coefficiente_di_correlazione = df["Secondi"].corr(indici)
    print("Coefficiente di correlazione", coefficiente_di_correlazione)
    if coefficiente_di_correlazione < 0 and coefficiente_di_correlazione > -1:
        print("Questo valore indica che maggiore è il numero di risoluzioni, minore è il tempo di risoluzione")
    elif coefficiente_di_correlazione == -1:
        print("Questo valore indica che ogni singola volta che si risolve il cubo il tempo di risoluzione è minore")
    elif coefficiente_di_correlazione > 0 and coefficiente_di_correlazione < 1:
        print("Questo valore indica che maggiore è il numero di risoluzioni, maggiore è il tempo di risoluzione")
    elif coefficiente_di_correlazione == 1:
        print("Questo valore indica che ogni singola volta che si risolve il cubo il tempo di risoluzione è maggiore")


def calcolo_distribuzione_dati(df_cubo:pandas.DataFrame):
    """Calcola la distribuzione dei dati di risoluzione con le percentuali.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
    
    Returns:
        None.
    """
    distrib = df_cubo["Secondi"].describe().round(decimals=2)
    print(
        "Numero di risoluzioni:", int(distrib.iloc[0]),
        "\nTempo medio:", distrib.iloc[1],
        "\nScarto quadratico medio:", distrib.iloc[2],
        "\nTempo minimo:", distrib.iloc[3],
        "\nTempo medio del 25% delle risoluzioni:", distrib.iloc[4],
        "\nTempo medio del 50% delle risoluzioni:", distrib.iloc[5],
        "\nTempo medio del 75% delle risoluzioni:", distrib.iloc[6],
        "\nTempo massimo:", distrib.iloc[7]
    )


def grafico_distribuzione_dati(df_cubo:pandas.DataFrame):
    """Crea un grafico con la distribuzione dei dati.
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
    
    Returns:
        None.
    """
    sns.violinplot(data=df_cubo, y=df_cubo["Secondi"])
    plt.title("Distibuzione dei dati di risoluzione")


def media_nel_tempo(df_cubo:pandas.DataFrame, num_risoluzioni:int = 5):
    """
    Calcola la media dei tempi delle risoluzioni per ogni 5 risoluzioni.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        num_risoluzioni (int): Numero di risoluzioni da prendere in considrazione per il calcolo della media.
    
    Returns:
        None.
    """
    print(df_cubo["Secondi"].rolling(num_risoluzioni).mean())


def grafico_media_nel_tempo(df_cubo:pandas.DataFrame, num_risoluzioni:int = 5):
    """Crea un grafico con la media dei tempi delle risoluzioni per ogni 5 risoluzioni.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.
        num_risoluzioni (int): Numero di risoluzioni da prendere in considrazione per il calcolo della media.

    Returns:
        None.
    """
    plt.figure(figsize=(11,5))
    df_cubo["Secondi"].rolling(num_risoluzioni).mean().plot()
    plt.title("Grafico con l'andamento della media")
    plt.xlabel("Numero risoluzioni")
    plt.ylabel("Secondi")


def num_risoluz_giorno_settimana(df_cubo:pandas.DataFrame):
    """Calcola il numero di risoluzioni in base al giorno della settimana.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    print(df_cubo.groupby(by="Giorno_settimana")["Giorno_settimana"]\
          .count().sort_values(ascending=False))


def grafico_num_risoluz_giorno_settimana(df_cubo:pandas.DataFrame):
    """Crea un grafico con il numero di risoluzioni in base al giorno della settimana.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    dati_per_grafico = df_cubo.groupby(by="Giorno_settimana")["Giorno_settimana"]\
    .count().sort_values(ascending=False)
    dati_per_grafico.plot(
        kind="barh",
        title="Risoluzioni in base al giorno della settimana",
        xlabel="Numero di risoluzioni",
        ylabel="Giorno della settimana",
        color=MARRONE)


def num_risoluz_fine_settimana(df_cubo:pandas.DataFrame):
    """Calcola il numero di risoluzioni fatte durante e alla fine della settimana.
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    num_risoluz = df_cubo.groupby(by="Tipo_giorno")["Tipo_giorno"].count()
    if len(num_risoluz) > 1:
        print("Numero risoluzioni dei giorni lavorativi:", num_risoluz.iloc[1],\
            "\nNumero risoluzioni del fine settimana:", num_risoluz.iloc[0])
    else:
        print("Dati non disponibili al momento.")


def grafico_num_risoluz_fine_settimana(df_cubo:pandas.DataFrame):
    """Crea un grafico con il numero di risoluzioni fatte durante e alla fine della settimana
    
    Params:
        df_cubo (pandas.DataFrame): DataFrame contenente i dati delle risoluzioni.

    Returns:
        None.
    """
    dati_per_grafico = df_cubo.groupby(by="Giorno_settimana")["Giorno_settimana"].count()
    dati_per_grafico = df_cubo.groupby(by="Tipo_giorno")["Tipo_giorno"].count()
    dati_per_grafico.plot(kind="barh",
                        title="Risoluzioni dei giorni lavorativi e fine settimana",
                        xlabel="Numero di risoluzioni",
                        ylabel="",
                        color=MARRONE)

