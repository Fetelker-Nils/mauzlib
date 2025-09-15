import os
class Paket:
    def __init__(self, paketname):
        self.paketname = paketname
    def erstelle(self):
        os.makedirs(self.paketname, exist_ok=True)
        with open(f"{self.paketname}/__init__.py", "w") as f:
            f.write("# Das ist die Datei wo alle Module importiert werden\n")
    def loesche(self):
        os.remove(self.paketname)
    def importiere_modul(self, modulname, *importsachen):
        with open(f"{self.paketname}/__init__.py", "a") as f:
            f.write(f"from .{modulname} import {", ".join(importsachen)}\n")
class Modul:
    def __init__(self, dateiname, paketname):
        self.dateiname = dateiname
        self.paketname = paketname
    def erstelle(self):
        with open(f"{self.paketname}/{self.dateiname}", "w") as f:
            f.write("# Das ist ein Modul")
    def erstelle_klasse(self, klassenname, *init_parameter):
        with open(f"{self.paketname}/{self.dateiname}", "a") as f:
            f.write(f"""
class {klassenname}:
    def __init__(self, {', '.join(init_parameter)}):
        pass
            """)
    def erstelle_funktion(self, funktionname, code, *parameter):
        with open(f"{self.paketname}/{self.dateiname}", "a") as f:
            f.write(f"""
def {funktionname}({", ".join(parameter)}):
    {code}
""")