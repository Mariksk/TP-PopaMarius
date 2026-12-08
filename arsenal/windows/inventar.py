import json
from dataclasses import dataclass


CAI_SUSPECTE = ("\\temp\\", "\\roaming\\")
SUSPECTE_ID = {4625, 1102, 7045}


@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
        cale = self.cale.lower()
        return any(fragment in cale for fragment in CAI_SUSPECTE)


@dataclass
class Eveniment:
    id: int
    nivel: str
    sursa: str
    cont: str
    mesaj: str

    def e_suspect(self):
        return self.id in SUSPECTE_ID or self.nivel.lower() == "critical"


def procese_din_json(cale):
    with open(cale, encoding="utf-8") as fisier:
        return [Proces(**date) for date in json.load(fisier)]


def evenimente_din_json(cale):
    with open(cale, encoding="utf-8") as fisier:
        return [Eveniment(**date) for date in json.load(fisier)]
