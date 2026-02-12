from dataclasses import dataclass

@dataclass
class Person:
    """
    Repräsentiert eine Bürgerin bzw. einen Bürger als einfaches Datenobjekt.
    """
    vorname: str
    nachname: str
    geburtsjahr: int
    wohnort: str

    
