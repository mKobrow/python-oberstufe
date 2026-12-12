# mediathek.py – vollständige Lösung zu Baustein 10 (Grundkurs-Fassung)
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


class Hoerbuch(Medium):
    def __init__(self, inventarnummer, titel, jahr, sprecher, dauer):
        super().__init__(inventarnummer, titel, jahr, 14, 0.50)
        self.__sprecher = sprecher
        self.__dauer = dauer

    def get_sprecher(self):
        return self.__sprecher

    def get_dauer(self):
        return self.__dauer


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
        treffer = []
        for medium in self.__medien:
            if suchtext.lower() in medium.get_titel().lower():
                treffer.append(medium)
        return treffer

    def ausleihen(self, inventarnummer, mitgliedsnummer, tag):
        medium = self.medium_suchen(inventarnummer)
        mitglied = self.mitglied_suchen(mitgliedsnummer)
        if medium is None or mitglied is None:
            print("Ausleihe abgelehnt: Medium oder Mitglied unbekannt.")
        elif medium.ist_ausgeliehen():
            print("Ausleihe abgelehnt: Das Medium ist bereits ausgeliehen.")
        elif mitglied.anzahl_ausleihen() >= 5:
            print("Ausleihe abgelehnt: Höchstens fünf Medien gleichzeitig.")
        else:
            ausleihe = Ausleihe(medium, mitglied, tag)
            self.__ausleihen.append(ausleihe)
            mitglied.ausleihe_hinzufuegen(ausleihe)
            medium.set_ausgeliehen(True)
            print("Ausgeliehen:", medium.info(), "– zurück bis Tag", ausleihe.rueckgabetag())

    def ausleihe_suchen(self, inventarnummer):
        for ausleihe in self.__ausleihen:
            if ausleihe.get_medium().get_inventarnummer() == inventarnummer:
                return ausleihe
        return None

    def rueckgabe(self, inventarnummer, tag):
        ausleihe = self.ausleihe_suchen(inventarnummer)
        if ausleihe is None:
            print("Rückgabe abgelehnt: Das Medium ist nicht ausgeliehen.")
            return 0.0
        self.__ausleihen.remove(ausleihe)
        ausleihe.get_mitglied().ausleihe_entfernen(ausleihe)
        ausleihe.get_medium().set_ausgeliehen(False)
        gebuehr = ausleihe.gebuehr(tag)
        print("Zurückgegeben:", ausleihe.get_medium().info(), "– Gebühr:", gebuehr, "€")
        return gebuehr


# Testablauf (Tage werden als Tag des Jahres gezählt: 1 bis 365)
mediathek = Mediathek("Mediathek am Warnowufer")
mediathek.medium_hinzufuegen(Buch(1001, "Der Schimmelreiter", 1888, "Theodor Storm", 160))
mediathek.medium_hinzufuegen(Buch(1002, "Python für Einsteiger", 2025, "M. Weber", 412))
mediathek.medium_hinzufuegen(DVD(2001, "Die Ostsee von oben", 2023, 90, 0))
mediathek.medium_hinzufuegen(Hoerbuch(3001, "Der Schimmelreiter", 2019, "Ulrich Noethen", 245))
mediathek.mitglied_aufnehmen(Mitglied(501, "Mia Krüger"))
mediathek.mitglied_aufnehmen(Mitglied(502, "Paul Brandt"))

for medium in mediathek.titel_suchen("schimmel"):
    print("Treffer:", medium.info())
mediathek.ausleihen(1001, 501, 40)
mediathek.ausleihen(2001, 501, 40)
mediathek.ausleihen(2001, 502, 41)
mediathek.rueckgabe(2001, 52)
mediathek.rueckgabe(1001, 60)
