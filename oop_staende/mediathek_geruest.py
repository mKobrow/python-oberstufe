# mediathek.py – Gerüst zu Baustein 10 (Austauschordner)
# Stellen mit TODO ergänzen Sie in den Aufgaben 10.3 bis 10.7.
class Medium:
    def __init__(self, inventarnummer, titel, jahr, leihfrist, gebuehr_pro_tag):
        self.__inventarnummer = inventarnummer
        self.__titel = titel
        self.__jahr = jahr
        self.__leihfrist = leihfrist
        self.__gebuehr_pro_tag = gebuehr_pro_tag
        self.__ausgeliehen = False

    def get_inventarnummer(self):
        return self.__inventarnummer

    def get_titel(self):
        return self.__titel

    def get_jahr(self):
        return self.__jahr

    def get_leihfrist(self):
        return self.__leihfrist

    def get_gebuehr_pro_tag(self):
        return self.__gebuehr_pro_tag

    def ist_ausgeliehen(self):
        return self.__ausgeliehen

    def set_ausgeliehen(self, wert):
        self.__ausgeliehen = wert

    def info(self):
        return str(self.__inventarnummer) + " " + self.__titel + " (" + str(self.__jahr) + ")"


class Buch(Medium):
    def __init__(self, inventarnummer, titel, jahr, autor, seiten):
        super().__init__(inventarnummer, titel, jahr, 28, 0.20)
        self.__autor = autor
        self.__seiten = seiten

    def get_autor(self):
        return self.__autor

    def get_seiten(self):
        return self.__seiten


class DVD(Medium):
    def __init__(self, inventarnummer, titel, jahr, laufzeit, fsk):
        super().__init__(inventarnummer, titel, jahr, 7, 1.00)
        self.__laufzeit = laufzeit
        self.__fsk = fsk

    def get_laufzeit(self):
        return self.__laufzeit

    def get_fsk(self):
        return self.__fsk


# TODO Aufgabe 10.3: Klasse Hoerbuch (Unterklasse von Medium)


class Mitglied:
    def __init__(self, mitgliedsnummer, name):
        self.__mitgliedsnummer = mitgliedsnummer
        self.__name = name
        self.__ausleihen = []

    def get_mitgliedsnummer(self):
        return self.__mitgliedsnummer

    def get_name(self):
        return self.__name

    def get_ausleihen(self):
        return self.__ausleihen

    def anzahl_ausleihen(self):
        return len(self.__ausleihen)

    def ausleihe_hinzufuegen(self, ausleihe):
        self.__ausleihen.append(ausleihe)

    def ausleihe_entfernen(self, ausleihe):
        self.__ausleihen.remove(ausleihe)


class Ausleihe:
    def __init__(self, medium, mitglied, tag):
        self.__medium = medium
        self.__mitglied = mitglied
        self.__tag = tag

    def get_medium(self):
        return self.__medium

    def get_mitglied(self):
        return self.__mitglied

    def get_tag(self):
        return self.__tag

    def rueckgabetag(self):
        return self.__tag + self.__medium.get_leihfrist()

    def gebuehr(self, heute):
        tage_zu_spaet = heute - self.rueckgabetag()
        if tage_zu_spaet > 0:
            return round(tage_zu_spaet * self.__medium.get_gebuehr_pro_tag(), 2)
        return 0.0


class Mediathek:
    def __init__(self, name):
        self.__name = name
        self.__medien = []
        self.__mitglieder = []
        self.__ausleihen = []

    def medium_hinzufuegen(self, medium):
        self.__medien.append(medium)

    def mitglied_aufnehmen(self, mitglied):
        self.__mitglieder.append(mitglied)

    def medium_suchen(self, inventarnummer):
        for medium in self.__medien:
            if medium.get_inventarnummer() == inventarnummer:
                return medium
        return None

    def mitglied_suchen(self, mitgliedsnummer):
        for mitglied in self.__mitglieder:
            if mitglied.get_mitgliedsnummer() == mitgliedsnummer:
                return mitglied
        return None

    def titel_suchen(self, suchtext):
        # TODO Aufgabe 10.4: Liste aller Medien liefern, deren Titel den Suchtext enthält
        pass

    def ausleihen(self, inventarnummer, mitgliedsnummer, tag):
        medium = self.medium_suchen(inventarnummer)
        mitglied = self.mitglied_suchen(mitgliedsnummer)
        if medium is None or mitglied is None:
            print("Ausleihe abgelehnt: Medium oder Mitglied unbekannt.")
        # TODO Aufgabe 10.5: weitere Prüfungen (bereits ausgeliehen? schon fünf Medien?)
        else:
            ausleihe = Ausleihe(medium, mitglied, tag)
            # TODO Aufgabe 10.5: Ausleihe in beiden Listen eintragen, Medium als ausgeliehen markieren
            print("Ausgeliehen:", medium.info(), "– zurück bis Tag", ausleihe.rueckgabetag())

    # TODO Aufgabe 10.7 (Erweiterung): ausleihe_suchen(inventarnummer) und rueckgabe(inventarnummer, tag)


# Testablauf (Tage werden als Tag des Jahres gezählt: 1 bis 365)
mediathek = Mediathek("Mediathek am Warnowufer")
mediathek.medium_hinzufuegen(Buch(1001, "Der Schimmelreiter", 1888, "Theodor Storm", 160))
mediathek.medium_hinzufuegen(Buch(1002, "Python für Einsteiger", 2025, "M. Weber", 412))
mediathek.medium_hinzufuegen(DVD(2001, "Die Ostsee von oben", 2023, 90, 0))
# mediathek.medium_hinzufuegen(Hoerbuch(3001, "Der Schimmelreiter", 2019, "Ulrich Noethen", 245))  # nach 10.3
mediathek.mitglied_aufnehmen(Mitglied(501, "Mia Krüger"))
mediathek.mitglied_aufnehmen(Mitglied(502, "Paul Brandt"))

# nach 10.4:
# for medium in mediathek.titel_suchen("schimmel"):
#     print("Treffer:", medium.info())
mediathek.ausleihen(1001, 501, 40)
mediathek.ausleihen(2001, 501, 40)
mediathek.ausleihen(2001, 502, 41)
# nach 10.7:
# mediathek.rueckgabe(2001, 52)
# mediathek.rueckgabe(1001, 60)
