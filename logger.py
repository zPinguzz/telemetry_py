import csv
import time
from datetime import datetime
import obd
import config


def run_logger():
    conn = obd.OBD(config.PORT) ## Connessione alla porta OBD specificata nel file di configurazione
    if not conn.is_connected():
        print("Connessione OBD fallita")
        return

    config.DATA_DIR.mkdir(exist_ok=True)
    path = config.DATA_DIR / f"session_{datetime.now():%Y%m%d_%H%M%S}.csv" ## formato standard per data e ora 
    t0 = time.time()
    print(f"Logging su {path} (Ctrl+C per fermare)") ## ci dice dove sta salvando i dati e come fermare il logger

    with open(path, "w", newline="") as f:
        w = csv.writer(f) ## crea un oggetto writer per scrivere i dati nel file CSV
        w.writerow(["time_s", "rpm"])
        try:
            while True:
                r = conn.query(obd.commands.RPM) ## legge il valore dei giri del motore (RPM) dalla connessione OBD
                if not r.is_null():
                    w.writerow([round(time.time() - t0, 3), r.value.magnitude]) ## scrive il tempo trascorso e il valore RPM nel file CSV
                    f.flush()
        except KeyboardInterrupt:
            pass

    conn.close()
    print("Sessione salvata")