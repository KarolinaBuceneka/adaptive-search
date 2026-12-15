"""Gatavošanas soļu komandas, taimeri, vēsture un makro"""

import re
from dataclasses import dataclass, field
from time import monotonic_ns

PIEMERS = "pievienot Vārīt pastu: 8 min"
VIENIBAS = {"sek": 1, "min": 60, "st": 3600}
SEKUNDE = 1_000_000_000


class KomandasKluda(ValueError):
    """Labojama komandas ievades vai izpildes kļūda."""


@dataclass(frozen=True)
class Triade:
    operators: str
    operands1: str | int
    operands2: int | None


@dataclass
class Solis:
    numurs: int
    nosaukums: str
    ilgums: int
    atlikums_ns: int = field(init=False)
    beigu_laiks: int | None = None
    pauzets: bool = False

    def __post_init__(self):
        self.atlikums_ns = self.ilgums * SEKUNDE

    def atlikums(self, tagad):
        if self.beigu_laiks is None:
            return self.atlikums_ns
        return max(0, self.beigu_laiks - tagad)

    def statuss(self, tagad):
        atlikums = self.atlikums(tagad)
        if atlikums == 0:
            return "Pabeigts"
        if self.beigu_laiks is not None:
            return "Darbojas"
        if self.pauzets:
            return "Pauzēts"
        return "Gatavs"

    def sakt(self, tagad):
        if self.beigu_laiks is None and self.atlikums_ns > 0:
            self.beigu_laiks = tagad + self.atlikums_ns

    def pauzet(self, tagad):
        if self.beigu_laiks is not None:
            self.pauzets = True
        self.atlikums_ns = self.atlikums(tagad)
        self.beigu_laiks = None

    def atiestatit(self):
        self.atlikums_ns = self.ilgums * SEKUNDE
        self.beigu_laiks = None
        self.pauzets = False

    def pagarinat(self, sekundes):
        papildlaiks = sekundes * SEKUNDE
        if self.beigu_laiks is None:
            self.atlikums_ns += papildlaiks
        else:
            self.beigu_laiks += papildlaiks


def parset_komandu(teksts):
    """Atgriež triādi datu izmaiņai vai None saraksta apskatei."""
    dalas = teksts.split(maxsplit=1)
    if not dalas:
        raise KomandasKluda(f"Ievadiet komandu, piemēram, {PIEMERS}")

    komanda = dalas[0].lower()
    dati = dalas[1].strip() if len(dalas) == 2 else ""

    if komanda == "pievienot":
        nosaukums, _, ilgums = dati.partition(":")
        nosaukums = nosaukums.strip()
        if not nosaukums:
            raise KomandasKluda(f"Norādiet soļa nosaukumu. Piemērs: {PIEMERS}")

        laiks = re.fullmatch(r"([0-9]+)\s+(sek|min|st)", ilgums.strip().lower())
        skaitlis = laiks[1].lstrip("0") if laiks else ""
        if not 1 <= len(skaitlis) <= 6:
            raise KomandasKluda(
                f"Aiz kola norādiet ilgumu no 1 līdz 999999 ar vienību sek, min vai st. "
                f"Piemērs: {PIEMERS}"
            )
        sekundes = int(skaitlis) * VIENIBAS[laiks[2]]
        return Triade("PIEVIENOT", nosaukums, sekundes)

    if komanda == "saraksts":
        if dati:
            raise KomandasKluda("Ievadiet tikai saraksts, bez papildu datiem.")
        return None

    if komanda in ("dzest", "dzēst"):
        if not re.fullmatch(r"[0-9]+", dati) or not dati.lstrip("0"):
            raise KomandasKluda("Norādiet pozitīvu veselu soļa numuru, piemēram, dzest 2.")
        try:
            numurs = int(dati.lstrip("0"))
        except ValueError:
            raise KomandasKluda("Numurs ir pārāk garš. Izvēlieties numuru no saraksta.") from None
        return Triade("DZEST", numurs, None)

    raise KomandasKluda("Nezināma komanda. Izmantojiet pievienot, saraksts vai dzest.")


class GatavosanasSoli:
    def __init__(self, pulkstenis=monotonic_ns):
        self.soli = []
        self.vesture = []
        self.makro = []
        self.ieraksta = False
        self.nakamais_numurs = 1
        self.pulkstenis = pulkstenis

    def darbojosais(self):
        return next((solis for solis in self.soli if solis.beigu_laiks is not None), None)

    def sakt_taimeri(self, solis):
        if self.darbojosais() is None:
            solis.sakt(self.pulkstenis())

    def atjaunot_secibu(self, tagad):
        """Pabeidz aktīvo soli un palaiž nākamo nepabeigto soli sarakstā."""
        aktivais = self.darbojosais()
        while aktivais is not None and aktivais.beigu_laiks <= tagad:
            
            beigas = aktivais.beigu_laiks
            aktivais.pauzet(beigas)
            atlikusie = self.soli[self.soli.index(aktivais) + 1:]
            aktivais = next((solis for solis in atlikusie if solis.atlikums(beigas) > 0), None)
            if aktivais is not None:
                aktivais.sakt(beigas)

    def apstradat(self, teksts):
        darbiba = parset_komandu(teksts)
        if darbiba is None:
            return "Parādīts gatavošanas soļu saraksts."
        return self.izpildit(darbiba)

    def izpildit(self, darbiba):
        """Kopīgā izpilde teksta komandām un makro soļiem."""
        if darbiba.operators == "PIEVIENOT":
            solis = Solis(self.nakamais_numurs, darbiba.operands1, darbiba.operands2)
            self.soli.append(solis)
            self.nakamais_numurs += 1
            self.vesture.append(("PIEVIENOT", solis.numurs, None))
            rezultats = f"Pievienots solis Nr. {solis.numurs}."
        elif darbiba.operators == "DZEST":
            for vieta, solis in enumerate(self.soli):
                if solis.numurs != darbiba.operands1:
                    continue

                tagad = self.pulkstenis()
                darbojas = solis.statuss(tagad) == "Darbojas"
                solis.pauzet(tagad)
                self.soli.pop(vieta)

                self.vesture.append(("DZEST", (solis, darbojas), vieta))
                rezultats = f"Dzēsts solis Nr. {solis.numurs}."
                break
            else:
                raise KomandasKluda(f"Soļa Nr. {darbiba.operands1} nav. Izvēlieties numuru no saraksta.")
        else:
            raise KomandasKluda("Nezināms darbības operators.")

        if self.ieraksta:
            self.makro.append(darbiba)
        return rezultats

    def atsaukt(self):
        if not self.vesture or self.ieraksta:
            return "Šobrīd nav iespējams atsaukt darbību."
        operators, dati, vieta = self.vesture.pop()
        if operators == "PIEVIENOT":
            self.soli = [solis for solis in self.soli if solis.numurs != dati]
            return f"Atsaukta soļa Nr. {dati} pievienošana."

        solis, darbojas = dati
        self.soli.insert(vieta, solis)
        if darbojas:
            self.sakt_taimeri(solis)
        return f"Atjaunots solis Nr. {solis.numurs}."

    def sakt_ierakstu(self):
        self.makro.clear()
        self.ieraksta = True
        return "Ieraksts sākts. Pievienojiet vai dzēsiet vismaz divus soļus."

    def beigt_ierakstu(self):
        self.ieraksta = False
        if len(self.makro) < 2:
            self.makro.clear()
            return "Makro saglabāšanai vajag vismaz divas veiksmīgas izmaiņas. Sāciet jaunu ierakstu."
        return f"Makro saglabāts. Darbību skaits — {len(self.makro)}."

    def palaist_makro(self):
        if self.ieraksta or not self.makro:
            return "Šobrīd nav makro, ko palaist."
        for numurs, darbiba in enumerate(self.makro, start=1):
            try:
                self.izpildit(darbiba)
            except KomandasKluda as kluda:
                return f"Makro apturēts {numurs}. solī. {kluda} Izpildīti soļi — {numurs - 1}."
        return f"Makro pabeigts. Izpildīti soļi — {len(self.makro)}."
