import argparse
from pathlib import Path

from analysis import load_session, summary
from logger import run_logger
from graph import plot_session, plot_compare


def main():
    while True:
        cmd = input("Comando (help per aiuto): ").strip(".") ## rimuove eventuali punti finali
        if cmd == "help":
            printhelp() ## stampa i comandi disponibili
        elif cmd == "log": ## avvia il log per prendere i dati
            run_logger()
        elif cmd.startswith("graph "): ## questo ci serve per vdere un grafico del log 
            file = cmd.removeprefix("graph ") ## rimuove il prefisso graph che viene usato per 
            if Path(file).exists():
                df = load_session(file) ## lo manda in analisi
                plot_session(df, title=file) ## crea il grafico con i dati di analisi
            else:
                print(f"File {file} non trovato") ## controllo per verificare se il file esiste
        elif cmd.startswith("compare "): ## comando per comparare due file di log 
            files = cmd.removeprefix("compare ").split() 
            sessions = {} ## crea un dizionario vuoto per salvare le sessioni di log
            for file in files:
                if Path(file).exists():
                    sessions[file] = load_session(file) ## se esiste il file manda i file in analsisi e li salva nel dizionario
                else:
                    print(f"File {file} non trovato")
            if len(sessions) > 1:
                plot_compare(sessions) ## crea il grafico di comparazione con i dati di analisi
        else:
            print("Comando sconosciuto")


if __name__ == "__main__":
    main()

def printhelp():
    print("Commands with syntax:")
    print("  log: starts logging data from OBD")
    print("  graph <file>: shows a graph of the data in the specified CSV file")
    print("  compare <file1> <file2>: shows a comparison graph of the two specified CSV files")