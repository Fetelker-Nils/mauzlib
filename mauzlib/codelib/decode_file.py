class DecodeCPyton:
    def __init__(self, filename, encoding="utf-8", errors="ignore"):
        self.filename = filename
        self.encoding = encoding
        self.errors = errors
        self.inhalt = ""
        self.f = None

    def __enter__(self):
        self.f = open(self.filename, "rb")  # Binärmodus
        return self  # wichtig, sonst ist "as d" im with-Block None

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.f:
            self.f.close()

    def decode_cpython(self):
        try:
            self.inhalt = self.f.read().decode()
            return self.inhalt
        except Exception as e:
            raise RuntimeError(f"Fehler beim Dekodieren von {self.filename}: {e}")

    def save_decoded(self, out_file):
        """Speichert den dekodierten Inhalt in eine neue Datei."""
        if not self.inhalt:
            self.decode_cpython()
        with open(out_file, "w", encoding=self.encoding, errors=self.errors) as out:
            out.write(self.inhalt)
    def print(self):
        return print(self.inhalt)
    


class Decode:
    def __init__(self, filename, write_typ="rb"):
        self.file = filename
        self.f = None
        self.inhalt = ""
        self.typ = write_typ
    def __enter__(self):
        self.f = open(f"{self.file}", f"{self.typ}")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.f:
            self.f.close()
    def decodiere(self):
        try:
            self.inhalt = self.f.read()
        except Exception as e:
            print(f"Fehler: {e}")
    def save(self, out_file):
        with open(f"out_file", "w") as out:
            out.write(f"{self.inhalt}")
    def print(self):
        print(self.inhalt)