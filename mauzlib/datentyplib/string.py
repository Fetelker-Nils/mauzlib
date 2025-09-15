class Str:
    def __init__(self, wert: str):
        if not isinstance(wert, str):
            raise TypeError("Wert muss ein String sein")
        self.wert = wert

    def __str__(self):
        return self.wert

    def __repr__(self):
        return f'Str("{self.wert}")'

    def __len__(self):
        return len(self.wert)

    def __getitem__(self, index):
        return Str(self.wert[index])

    def __iter__(self):
        for char in self.wert:
            yield Str(char)

    # Operatoren
    def __add__(self, other):
        if isinstance(other, Str):
            return Str(self.wert + other.wert)
        elif isinstance(other, str):
            return Str(self.wert + other)
        return NotImplemented

    def __iadd__(self, other):
        if isinstance(other, Str):
            self.wert += other.wert
        elif isinstance(other, str):
            self.wert += other
        else:
            return NotImplemented
        return self

    def __mul__(self, zahl: int):
        if isinstance(zahl, int):
            return Str(self.wert * zahl)
        return NotImplemented

    def __imul__(self, zahl: int):
        if isinstance(zahl, int):
            self.wert *= zahl
            return self
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Str):
            return self.wert == other.wert
        elif isinstance(other, str):
            return self.wert == other
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Str):
            return self.wert < other.wert
        elif isinstance(other, str):
            return self.wert < other
        return NotImplemented

    def __contains__(self, item):
        if isinstance(item, Str):
            return item.wert in self.wert
        elif isinstance(item, str):
            return item in self.wert
        return False

    # String-Methoden
    def upper(self):
        return Str(self.wert.upper())

    def lower(self):
        return Str(self.wert.lower())

    def title(self):
        return Str(self.wert.title())

    def capitalize(self):
        return Str(self.wert.capitalize())

    def split(self, sep=None, maxsplit=-1):
        return [Str(s) for s in self.wert.split(sep, maxsplit)]

    def join(self, iterable):
        return Str(self.wert.join([str(s) for s in iterable]))

    def replace(self, old, new, count=-1):
        if isinstance(old, Str):
            old = old.wert
        if isinstance(new, Str):
            new = new.wert
        return Str(self.wert.replace(old, new, count))

    def strip(self, chars=None):
        return Str(self.wert.strip(chars))

    def startswith(self, prefix):
        if isinstance(prefix, Str):
            prefix = prefix.wert
        return self.wert.startswith(prefix)

    def endswith(self, suffix):
        if isinstance(suffix, Str):
            suffix = suffix.wert
        return self.wert.endswith(suffix)

    # Encoding/Decoding
    def encode(self, encoding="utf-8", typ="strict"):
        return self.wert.encode(encoding, typ)

    @classmethod
    def decode(cls, data: bytes, encoding="utf-8", typ="strict"):
        if not isinstance(data, (bytes, bytearray)):
            raise TypeError("decode erwartet Bytes oder Bytearray")
        return cls(data.decode(encoding, typ))
