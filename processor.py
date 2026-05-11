from datetime import datetime

def validate_and_parse(raw_value, raw_timestamp):
    """
    Validira vhodne podatke in vrne (value, timestamp_obj, custom_ts_str)
    """
    # 1. Preverjanje praznih podatkov
    if raw_value is None or raw_timestamp == "":
        raise ValueError("Manjkajoči podatki!")

    # 2. Validacija vrednosti (mora biti številka)
    try:
        clean_value = float(raw_value)
    except ValueError:
        raise ValueError(f"Neveljavna vrednost meritve: {raw_value}")

    # 3. Validacija in pretvorba časovnega žiga
    # Preverimo dolžino (14 znakov za hhmmssddmmllll)
    if len(raw_timestamp) != 14 or not raw_timestamp.isdigit():
        raise ValueError(f"Napačen format časovnega žiga: {raw_timestamp}")

    try:
        # Pretvorba v pravi Python objekt za bazo
        dt_obj = datetime.strptime(raw_timestamp, "%H%M%S%d%m%Y")
    except ValueError:
        raise ValueError(f"Neveljaven datum ali čas: {raw_timestamp}")

    return clean_value, dt_obj, raw_timestamp

# TESTIRANJE
if __name__ == "__main__":
    try:
        val, dt, ts = validate_and_parse("25.4", "12300017042026")
        print(f"Uspeh! Vrednost: {val}, Čas: {dt}")
    except ValueError as e:
        print(f"Validacija spodletela: {e}")