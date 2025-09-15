class with_:
    def __init__(self, funktion: str, with_as=False, as_name=None, indent=0):
        self.inhalt = ""
        self.indent = indent
        self.lines = []  # speichert alle Zeilen

        if with_as and as_name is not None:
            self.header = f"{'    '*indent}with {funktion} as {as_name}:\n"
        elif not with_as:
            self.header = f"{'    '*indent}with {funktion}:\n"
        else:
            raise TypeError("Wenn 'with_as=True', muss auch 'as_name' gesetzt sein")

    def add_line(self, text: str):
        """Fügt eine einzelne Codezeile ein"""
        self.lines.append(f"{'    '*(self.indent+1)}{text}")

    def add_textblock(self, as_name: str, text: str):
        """Mehrzeiligen Text automatisch in f.write(...) zerlegen"""
        for line in text.splitlines():
            self.add_line(f'{as_name}.write("{line}\\n")')

    def nested_with(self, funktion: str, with_as=False, as_name=None):
        """Erzeugt ein verschachteltes with-Objekt"""
        return with_(funktion, with_as, as_name, indent=self.indent+1)

    def render(self) -> str:
        """Erzeugt den kompletten String"""
        return self.header + "\n".join(self.lines) + "\n"

    def run(self, globals_=None, locals_=None):
        code = self.render()
        try:
            exec(code, globals_ if globals_ else {}, locals_ if locals_ else {})
        except Exception as e:
            print(f"Fehler beim Ausführen: {e}")
        return code  # gibt den generierten Code zurück
