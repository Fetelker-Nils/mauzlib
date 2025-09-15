import random

class MatheAufgabe:
    def __init__(self, schwierigkeit=1, anzahl=5, zufall=True, division=False):
        self.schwierigkeit = schwierigkeit   # bestimmt den Zahlenbereich
        self.anzahl = anzahl                 # wie viele Aufgaben pro Durchlauf
        self.zufall = zufall                 # True = zufällige Aufgaben
        self.richtig = 0
        self.falsch = 0
        self.div = division

    def generiere_zahl(self):
        # Schwierigkeitsstufen: je höher, desto größere Zahlen
        if self.schwierigkeit == 1:
            return random.randint(1, 10)
        elif self.schwierigkeit == 2:
            return random.randint(1, 50)
        elif self.schwierigkeit == 3:
            return random.randint(1, 100)
        else:
            return random.randint(1, 1000)

    def generiere_operator(self):
        if self.div:
            return random.choice(["+", "-", "*", "/"])
        else:
            return random.choice(["+", "-", "*"])

    def berechne(self, op1, op, op2):
        if op == "+":
            return op1 + op2
        elif op == "-":
            return op1 - op2
        elif op == "*":
            return op1 * op2
        elif op == "/":
            # Ganzzahlige Division
            if op2 == 0:
                return None
            return op1 // op2

    def rechne(self, op1, op, op2):
        # Kein Teilen durch 0
        if op == "/" and op2 == 0:
            op2 = 1

        symbol = "x" if op == "*" else op
        loesung = self.berechne(op1, op, op2)

        antwort = input(f"Was gibt {op1} {symbol} {op2}?: (oder ? wenn du es nicht weißt) ")

        if antwort.strip() == "?":
            print("Du hast angegeben, dass du die Antwort nicht weißt.\n")
            self.falsch += 1  # optional: ? als „falsch“ werten
        else:
            try:
                if int(antwort) == loesung:
                    print("✅ Richtig!\n")
                    self.richtig += 1
                else:
                    print(f"❌ Falsch! Richtige Antwort: {loesung}\n")
                    self.falsch += 1
            except ValueError:
                print(f"⚠️ Ungültige Eingabe! Richtige Antwort: {loesung}\n")
                self.falsch += 1

    def starte(self):
        print(f"\nStarte Rechentraining: {self.anzahl} Aufgaben "
              f"(Schwierigkeit {self.schwierigkeit}, Zufall={self.zufall})\n")

        for i in range(1, self.anzahl + 1):
            if self.zufall:
                op1 = self.generiere_zahl()
                op2 = self.generiere_zahl()
                op = self.generiere_operator()
                # Kein Teilen durch 0
                if op == "/" and op2 == 0:
                    op2 = 1
                print(f"Aufgabe {i}:")
                self.rechne(op1, op, op2)
            else:
                print("⚠️ Zufall ist ausgeschaltet! Nutze rechne(op1, op, op2) manuell.")
                break

        # Auswertung
        if self.zufall:
            print("----- Auswertung -----")
            print(f"Richtig: {self.richtig}")
            print(f"Falsch : {self.falsch}")
            print(f"Punkte : {self.richtig}/{self.anzahl}")
