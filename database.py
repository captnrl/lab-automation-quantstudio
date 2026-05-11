from sqlalchemy import create_engine
from models import Base

# 1. Ustvarimo "Engine" (povezavo do baze)
# sqlite:///laboratory.db pomeni: ustvari datoteko laboratory.db v isti mapi
engine = create_engine('sqlite:///laboratory.db', echo=True)

def init_db():
    # 2. Ukaz, ki pogleda Base in ustvari vse tabele, ki jih Base pozna
    Base.metadata.create_all(engine)
    print("Baza podatkov in tabele so uspešno ustvarjene!")

if __name__ == "__main__":
    init_db()