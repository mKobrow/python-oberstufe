# bank.py – Stand nach Sicherung 8.B (Vererbung)
class Kunde:
    def __init__(self, kundennummer, name, vorname, geburtsdatum):
        self.__kundennummer = kundennummer
        self.__name = name
        self.__vorname = vorname
        self.__geburtsdatum = geburtsdatum

    def get_kundennummer(self):
        return self.__kundennummer

    def get_name(self):
        return self.__name

    def get_vorname(self):
        return self.__vorname

    def get_geburtsdatum(self):
        return self.__geburtsdatum

    def set_name(self, neuer_name):
        if neuer_name != "":
            self.__name = neuer_name
        else:
            print("Der Name darf nicht leer sein.")

    def daten_drucken(self):
        print("Kundennummer:", self.__kundennummer)
        print("Name:", self.__vorname, self.__name)
        print("Geboren am:", self.__geburtsdatum)


class Konto:
    def __init__(self, kontonummer, pin, inhaber):
        self.__kontonummer = kontonummer
        self.__pin = pin
        self.__inhaber = inhaber
        self.__kontostand = 0.0
        self.__dispo = 500.0
        self.__buchungen = []

    def get_kontonummer(self):
        return self.__kontonummer

    def get_inhaber(self):
        return self.__inhaber

    def get_kontostand(self):
        return self.__kontostand

    def get_dispo(self):
        return self.__dispo

    def set_dispo(self, neuer_dispo):
        if neuer_dispo < 0 or neuer_dispo > 5000:
            print("Dispo abgelehnt: erlaubt sind 0 bis 5000 €.")
        elif self.__kontostand < -neuer_dispo:
            print("Dispo abgelehnt: Das Konto ist bereits weiter im Minus.")
        else:
            self.__dispo = neuer_dispo

    def set_pin(self, neue_pin):
        if len(neue_pin) == 4 and neue_pin.isdigit():
            self.__pin = neue_pin
        else:
            print("PIN abgelehnt: Die PIN muss aus genau vier Ziffern bestehen.")

    def pin_pruefen(self, eingabe):
        return eingabe == self.__pin

    def einzahlen(self, betrag):
        if betrag > 0:
            self.__kontostand = self.__kontostand + betrag
            self.__buchungen.append(betrag)
        else:
            print("Einzahlung abgelehnt: Der Betrag muss positiv sein.")

    def abheben(self, betrag):
        if betrag <= 0:
            print("Abhebung abgelehnt: Der Betrag muss positiv sein.")
        elif self.__kontostand - betrag >= -self.__dispo:
            self.__kontostand = self.__kontostand - betrag
            self.__buchungen.append(-betrag)
        else:
            print("Abhebung abgelehnt: Der Dispo reicht nicht aus.")

    def ueberweisen(self, betrag, zielkonto):
        if betrag <= 0:
            print("Überweisung abgelehnt: Der Betrag muss positiv sein.")
        elif self.__kontostand - betrag >= -self.__dispo:
            self.__kontostand = self.__kontostand - betrag
            self.__buchungen.append(-betrag)
            zielkonto.einzahlen(betrag)
        else:
            print("Überweisung abgelehnt: Der Dispo reicht nicht aus.")

    def auszug_drucken(self):
        print("Kontoauszug für Konto", self.__kontonummer)
        print("Inhaber:", self.__inhaber.get_vorname(), self.__inhaber.get_name())
        for buchung in self.__buchungen:
            print(buchung, "€")
        print("Kontostand:", self.__kontostand, "€")


class Sparkonto(Konto):
    def __init__(self, kontonummer, pin, inhaber, zinssatz):
        super().__init__(kontonummer, pin, inhaber)
        self.__zinssatz = zinssatz
        self.set_dispo(0)

    def get_zinssatz(self):
        return self.__zinssatz

    def zinsen_gutschreiben(self):
        zinsen = round(self.get_kontostand() * self.__zinssatz / 100 / 12, 2)
        if zinsen > 0:
            self.einzahlen(zinsen)


class Girokonto(Konto):
    def __init__(self, kontonummer, pin, inhaber, monatsgebuehr):
        super().__init__(kontonummer, pin, inhaber)
        self.__monatsgebuehr = monatsgebuehr

    def get_monatsgebuehr(self):
        return self.__monatsgebuehr

    def gebuehr_abbuchen(self):
        self.abheben(self.__monatsgebuehr)


class Bank:
    def __init__(self, name):
        self.__name = name
        self.__konten = []

    def get_name(self):
        return self.__name

    def konto_hinzufuegen(self, konto):
        self.__konten.append(konto)

    def anzahl_konten(self):
        return len(self.__konten)

    def gesamtbestand(self):
        summe = 0.0
        for konto in self.__konten:
            summe = summe + konto.get_kontostand()
        return summe

    def konto_suchen(self, kontonummer):
        for konto in self.__konten:
            if konto.get_kontonummer() == kontonummer:
                return konto
        return None

    def konto_aufloesen(self, kontonummer):
        konto = self.konto_suchen(kontonummer)
        if konto is None:
            print("Kein Konto mit dieser Nummer.")
        elif konto.get_kontostand() != 0:
            print("Auflösung abgelehnt: Der Kontostand muss 0 € betragen.")
        else:
            self.__konten.remove(konto)

    def konten_von(self, kunde):
        ergebnis = []
        for konto in self.__konten:
            if konto.get_inhaber() is kunde:
                ergebnis.append(konto)
        return ergebnis

    def ueberweisen(self, von_nummer, nach_nummer, betrag):
        von = self.konto_suchen(von_nummer)
        nach = self.konto_suchen(nach_nummer)
        if von is None or nach is None:
            print("Überweisung abgelehnt: Kontonummer unbekannt.")
        else:
            von.ueberweisen(betrag, nach)

# Testablauf
bank = Bank("WarnowBank Rostock")
kunde1 = Kunde(4711, "Lehmann", "Jan", "14.05.1988")
kunde2 = Kunde(4712, "Schulz", "Anna", "02.11.1995")
giro1 = Girokonto(987654321, "1234", kunde1, 4.0)
spar1 = Sparkonto(30030030, "4711", kunde1, 2.4)
giro2 = Girokonto(65193275, "0815", kunde2, 4.0)
bank.konto_hinzufuegen(giro1)
bank.konto_hinzufuegen(spar1)
bank.konto_hinzufuegen(giro2)
giro1.einzahlen(2020)
giro1.ueberweisen(1000, spar1)
spar1.abheben(1200)
spar1.zinsen_gutschreiben()
giro1.gebuehr_abbuchen()
print("Gesamtbestand:", bank.gesamtbestand(), "€")
spar1.auszug_drucken()
