"""Tkinter saskarne gatavošanas soļiem un taimeriem"""

import tkinter as tk
from tkinter import ttk

from komandas import GatavosanasSoli, KomandasKluda, PIEMERS, SEKUNDE


def formatet_laiku(sekundes):
    stundas, atlikums = divmod(sekundes, 3600)
    minutes, sekundes = divmod(atlikums, 60)
    if stundas:
        return f"{stundas}:{minutes:02d}:{sekundes:02d}"
    return f"{minutes:02d}:{sekundes:02d}"


class Saskarne:
    def __init__(self, logs, dati=None):
        self.logs = logs
        self.dati = dati if dati is not None else GatavosanasSoli()
        logs.title("Gatavošanas taimeri")
        logs.geometry("610x380")
        logs.minsize(530, 315)
        saturs = ttk.Frame(logs, padding=12)
        saturs.pack(fill="both", expand=True)
        ttk.Label(saturs, text="Gatavošanas taimeri", font=("TkDefaultFont", 16, "bold")).pack(anchor="w")
        ttk.Label(saturs, text="Teksta komanda").pack(anchor="w", pady=(12, 4))
        self.izveidot_komandu_rindu(saturs)
        self.izveidot_makro_rindu(saturs)
        self.rezultats = ttk.Label(saturs, wraplength=490, justify="left")
        self.rezultats.pack(anchor="w", pady=(0, 8))

        self.izveidot_taimera_pogas(saturs)
        self.izveidot_tabulu(saturs)

        self.atjaunot("Ievadiet gatavošanas soļa komandu.")
        self.ievade.focus_set()
        self.atjaunot_laiku()

    def izveidot_komandu_rindu(self, saturs):
        komandas = ttk.Frame(saturs)
        komandas.pack(fill="x")
        self.ievade = ttk.Entry(komandas)
        self.ievade.pack(side="left", fill="x", expand=True)
        self.ievade.bind("<Return>", self.izpildit_komandu)
        self.izpildit = ttk.Button(komandas, text="Izpildīt", command=self.izpildit_komandu)
        self.izpildit.pack(side="left", padx=6)
        self.atsaukt = ttk.Button(komandas, text="Atsaukt", command=self.atsaukt_darbibu)
        self.atsaukt.pack(side="left")
        ttk.Label(saturs, text=f"{PIEMERS}   |   saraksts   |   dzest 2").pack(anchor="w", pady=6)

    def izveidot_makro_rindu(self, saturs):
        makro = ttk.Frame(saturs)
        makro.pack(fill="x", pady=(4, 8))
        self.ierakstit = ttk.Button(makro, text="Sākt ierakstu", command=self.sakt_ierakstu)
        self.beigt = ttk.Button(makro, text="Beigt ierakstu", command=self.beigt_ierakstu)
        self.palaist = ttk.Button(makro, text="Palaist makro", command=self.palaist_makro)
        self.ierakstit.pack(side="left")
        self.beigt.pack(side="left", padx=6)
        self.palaist.pack(side="left")
        self.makro_statuss = ttk.Label(makro)
        self.makro_statuss.pack(side="left", padx=8)

    def izveidot_taimera_pogas(self, saturs):
        taimeri = ttk.Frame(saturs)
        taimeri.pack(fill="x", pady=(0, 8))
        stils = ttk.Style(self.logs)
        stils.configure("Taimeris.TButton", padding=(9, 6))
        self.sakt = ttk.Button(taimeri, text="Sākt / turpināt", command=self.sakt_taimeri)
        self.pauze = ttk.Button(taimeri, text="Pauze", command=self.pauzet_taimeri)
        self.atiestatit = ttk.Button(taimeri, text="Atiestatīt", command=self.atiestatit_taimeri)
        for poga in (self.sakt, self.pauze, self.atiestatit):
            poga.configure(style="Taimeris.TButton")
            poga.pack(side="left", padx=(0, 6))
        self.minutes = ttk.Entry(taimeri, width=4, justify="center")
        self.minutes.insert(0, "2")
        self.minutes.bind("<Return>", self.pagarinat_taimeri)
        self.minutes.pack(side="left", padx=(4, 3))
        ttk.Label(taimeri, text="min").pack(side="left", padx=(0, 4))
        self.pievienot_laiku = ttk.Button(
            taimeri, text="Pievienot laiku", style="Taimeris.TButton", command=self.pagarinat_taimeri
        )
        self.pievienot_laiku.pack(side="left")

    def izveidot_tabulu(self, saturs):
        ramis = ttk.Frame(saturs)
        ramis.pack(fill="both", expand=True)
        kolonnas = (
            ("nr", "Nr.", 40),
            ("nosaukums", "Gatavošanas solis", 180),
            ("ilgums", "Ilgums", 75),
            ("atlikums", "Atlicis", 75),
            ("statuss", "Statuss", 90),
        )
        self.tabula = ttk.Treeview(
            ramis, columns=[kolonna[0] for kolonna in kolonnas],
            show="headings", selectmode="browse",
        )
        for kolonna, virsraksts, platums in kolonnas:
            self.tabula.heading(kolonna, text=virsraksts)
            self.tabula.column(kolonna, width=platums, stretch=kolonna == "nosaukums")
        ritjosla = ttk.Scrollbar(ramis, orient="vertical", command=self.tabula.yview)
        self.tabula.configure(yscrollcommand=ritjosla.set)
        ritjosla.pack(side="right", fill="y")
        self.tabula.pack(side="left", fill="both", expand=True)
        self.tabula.tag_configure("pabeigts", foreground="#21623c")
        self.tabula.tag_configure("darbojas", background="#e1efff")
        self.tabula.bind("<<TreeviewSelect>>", self.atjaunot_taimera_pogas)

    def izpildit_komandu(self, _notikums=None):
        try:
            pazinojums = self.dati.apstradat(self.ievade.get())
        except KomandasKluda as kluda:
            pazinojums = f"Kļūda. {kluda}"
        else:
            self.ievade.delete(0, "end")
        self.atjaunot(pazinojums)
        self.ievade.focus_set()

    def atsaukt_darbibu(self):
        self.atjaunot(self.dati.atsaukt())

    def sakt_ierakstu(self):
        self.atjaunot(self.dati.sakt_ierakstu())
        self.ievade.focus_set()

    def beigt_ierakstu(self):
        self.atjaunot(self.dati.beigt_ierakstu())

    def palaist_makro(self):
        self.atjaunot(self.dati.palaist_makro())

    def izveletais_solis(self):
        # Bez atlases pogas attiecas uz aktivo vai pirmo nepabeigto soli
        atlase = self.tabula.selection()
        if atlase:
            return next((solis for solis in self.dati.soli if str(solis.numurs) == atlase[0]), None)
        return self.dati.darbojosais() or next(
            (solis for solis in self.dati.soli if solis.atlikums_ns > 0), None
        )

    def sakt_taimeri(self):
        solis = self.izveletais_solis()
        if solis:
            self.dati.sakt_taimeri(solis)
            self.tabula.selection_set(str(solis.numurs))
            self.atjaunot_rindas()

    def pauzet_taimeri(self):
        solis = self.izveletais_solis()
        tagad = self.dati.pulkstenis()
        if solis and solis.statuss(tagad) == "Darbojas":
            solis.pauzet(tagad)
            self.atjaunot_rindas()

    def atiestatit_taimeri(self):
        solis = self.izveletais_solis()
        if solis:
            solis.atiestatit()
            self.atjaunot_rindas()

    def pagarinat_taimeri(self, _notikums=None):
        solis = self.izveletais_solis()
        if solis is None or solis.atlikums(self.dati.pulkstenis()) == 0:
            return
        ievade = self.minutes.get().strip().lstrip("0")
        if not (ievade.isascii() and ievade.isdecimal() and len(ievade) <= 6):
            self.rezultats.configure(text="Ievadiet pozitīvu veselu minūšu skaitu (1–999999).")
            return
        minutes = int(ievade)
        solis.pagarinat(minutes * 60)
        self.rezultats.configure(text=f"Soļa Nr. {solis.numurs} atlikums pagarināts par {minutes} min.")
        self.atjaunot_rindas()

    def atjaunot_taimera_pogas(self, _notikums=None):
        solis = self.izveletais_solis()
        statuss = solis.statuss(self.dati.pulkstenis()) if solis else ""
        var_sakt = statuss in ("Gatavs", "Pauzēts") and self.dati.darbojosais() is None
        self.sakt.configure(state="normal" if var_sakt else "disabled")
        self.pauze.configure(state="normal" if statuss == "Darbojas" else "disabled")
        self.atiestatit.configure(state="normal" if solis else "disabled")
        self.pievienot_laiku.configure(state="normal" if solis and statuss != "Pabeigts" else "disabled")

    def atjaunot_rindas(self):
        tagad = self.dati.pulkstenis()
        for solis in self.dati.soli:
            atlikums = (solis.atlikums(tagad) + SEKUNDE - 1) // SEKUNDE
            statuss = solis.statuss(tagad)
            vertibas = (solis.numurs, solis.nosaukums, formatet_laiku(solis.ilgums),
                        formatet_laiku(atlikums), statuss)
            self.tabula.item(str(solis.numurs), values=vertibas,
                             tags=(statuss.lower(),))
        self.atjaunot_taimera_pogas()

    def atjaunot_laiku(self):
        ieprieksejais = self.dati.darbojosais()
        self.dati.atjaunot_secibu(self.dati.pulkstenis())
        aktivais = self.dati.darbojosais()
        if aktivais and aktivais is not ieprieksejais:
            self.tabula.selection_set(str(aktivais.numurs))
            self.tabula.see(str(aktivais.numurs))
        self.atjaunot_rindas()
        self.logs.after(150, self.atjaunot_laiku)

    def atjaunot(self, pazinojums):
        ieraksta = self.dati.ieraksta
        self.atsaukt.configure(state="normal" if self.dati.vesture and not ieraksta else "disabled")
        self.ierakstit.configure(state="disabled" if ieraksta else "normal")
        self.beigt.configure(state="normal" if ieraksta else "disabled")
        self.palaist.configure(state="normal" if self.dati.makro and not ieraksta else "disabled")
        makro_teksts = "Ieraksta soļi" if ieraksta else "Makro soļi"
        self.makro_statuss.configure(text=f"{makro_teksts} ({len(self.dati.makro)})")

        numuri = {str(solis.numurs) for solis in self.dati.soli}
        for rinda in self.tabula.get_children():
            if rinda not in numuri:
                self.tabula.delete(rinda)
        for vieta, solis in enumerate(self.dati.soli):
            numurs = str(solis.numurs)
            if self.tabula.exists(numurs):
                self.tabula.move(numurs, "", vieta)
            else:
                self.tabula.insert("", vieta, iid=numurs)
        if not self.dati.soli:
            pazinojums += " Gatavošanas soļu saraksts ir tukšs."
        self.rezultats.configure(text=pazinojums)
        self.atjaunot_rindas()


if __name__ == "__main__":
    logs = tk.Tk()
    saskarne = Saskarne(logs)
    logs.mainloop()
