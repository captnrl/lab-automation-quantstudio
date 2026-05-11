from sqlalchemy.orm import sessionmaker
from database import engine
from models import Device, Measurement, Log
import datetime

# 1. Pripravimo sejo
Session = sessionmaker(bind=engine)
session = Session()

try:
    # 2. Ustvarimo napravo (to bi v realnosti naredil enkrat ob nastavitvi)
    qs5 = Device(name="QuantStudio 5", serial_number="QS5-12345")
    session.add(qs5)
    session.flush() # To nam omogoči, da dobimo ID naprave, preden končamo

    # 3. Ustvarimo testno meritev
    # Zahtevan format: [hhmmssddmmllll] -> npr. 14300009052026
    timestamp_str = "14300009052026" 
    
    nova_meritev = Measurement(
        device_id=qs5.id,
        value=24.5,
        timestamp_custom=timestamp_str
    )
    session.add(nova_meritev)

    # 4. Zapišemo log o uspehu
    nov_log = Log(level="INFO", message="Testni vnos uspešen.")
    session.add(nov_log)

    # 5. POTRDITEV (dejanski zapis v datoteko)
    session.commit()
    print("Podatki so uspešno shranjeni v bazo!")

except Exception as e:
    session.rollback() # Če gre karkoli narobe, prekliči vse
    print(f"Napaka: {e}")

finally:
    session.close() # Vedno zapri sejo