import time
import os
import pandas as pd
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from sqlalchemy.orm import sessionmaker

from database import engine
from models import Device, Measurement, Log
from processor import validate_and_parse

# Nastavitev seje
Session = sessionmaker(bind=engine)

class DataHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith('.csv'):
            print(f"Zaznana nova datoteka: {event.src_path}")
            self.process_csv(event.src_path)

    def process_csv(self, file_path):
        session = Session()
        try:
            # V realnosti bi napravo poiskali v bazi po S/N iz datoteke
            # Za prototip vzamemo prvo obstoječo napravo
            device = session.query(Device).first()
            
            # Branje CSV (predpostavimo ; kot ločilo in , za decimalke)
            df = pd.read_csv(file_path, sep=';')

            for index, row in df.iterrows():
                try:
                    # VALIDACIJA (uporabiva najin modul processor.py)
                    val, dt, ts_custom = validate_and_parse(str(row['vrednost']), str(row['timestamp']))
                    
                    # Preverjanje podvajanja (idempotenca)
                    exists = session.query(Measurement).filter_by(timestamp_custom=ts_custom).first()
                    if exists:
                        print(f"Vrstica {index} že obstaja, preskakujem.")
                        continue

                    # Zapis meritve
                    new_m = Measurement(device_id=device.id, value=val, timestamp_custom=ts_custom)
                    session.add(new_m)
                    
                except Exception as e:
                    # LOGIRANJE NAPAKE v bazo
                    error_log = Log(level="ERROR", message=f"Napaka v vrstici {index}: {str(e)}")
                    session.add(error_log)

            session.commit()
            print(f"Obdelava datoteke {file_path} končana.")
            
        except Exception as e:
            session.rollback()
            print(f"Kritična napaka pri obdelavi datoteke: {e}")
        finally:
            session.close()

# Zagon opazovalca
if __name__ == "__main__":
    # Preveri, če mapa obstaja
    if not os.path.exists("incoming_data"):
        os.makedirs("incoming_data")

    observer = Observer()
    handler = DataHandler()
    observer.schedule(handler, path='incoming_data', recursive=False)
    
    print("Bobi Watcher teče... Odloži CSV v mapo 'incoming_data'. (Ctrl+C za izhod)")
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()