import os

class Paket:
    def __init__(self, paketname, standardimports=None):
        self.paketname = paketname
        self.standardimports = standardimports or []

    def erstelle(self):
        """Erstellt das Paketverzeichnis mit __init__.py"""
        os.makedirs(self.paketname, exist_ok=True)
        with open(f"{self.paketname}/__init__.py", "w") as f:
            f.write("# Paket-Initialisierung\n")
            for modul in self.standardimports:
                f.write(f"import {modul}\n")

    def importiere_modul(self, modulname, *importsachen):
        """Fügt Importe zu __init__.py hinzu"""
        with open(f"{self.paketname}/__init__.py", "a") as f:
            f.write(f"from .{modulname} import {', '.join(importsachen)}\n")

    def loesche(self):
        """Löscht das Paket (nur Verzeichnis, nicht rekursiv)"""
        if os.path.exists(self.paketname):
            os.rmdir(self.paketname)


class Modul:
    def __init__(self, dateiname, paketname):
        self.dateiname = dateiname
        self.paketname = paketname

    def erstelle(self):
        """Erstellt die Moduldatei"""
        os.makedirs(self.paketname, exist_ok=True)
        with open(f"{self.paketname}/{self.dateiname}", "w") as f:
            f.write("# Modul-Datei\n\n")

    def erstelle_klasse(self, klassenname, *init_parameter, docstring=None, methoden=None):
        """Erstellt eine Klasse mit Konstruktor und optionalen Methoden"""
        methoden = methoden or []
        with open(f"{self.paketname}/{self.dateiname}", "a") as f:
            f.write(f"class {klassenname}:\n")
            
            # Docstring der Klasse
            if docstring:
                f.write(f"    \"\"\"{docstring}\"\"\"\n")
            
            # Konstruktor
            if init_parameter:
                f.write(f"    def __init__(self, {', '.join(init_parameter)}):\n")
                for param in init_parameter:
                    f.write(f"        self.{param} = {param}\n")
            else:
                f.write("    def __init__(self):\n        pass\n")
            
            # Methoden
            for name, params, body_lines, method_doc in methoden:
                f.write(f"\n    def {name}({', '.join(params)}):\n")
                if method_doc:
                    f.write(f"        \"\"\"{method_doc}\"\"\"\n")
                for line in body_lines:
                    f.write(f"        {line}\n")

    def erstelle_funktion(self, funktionname, code_lines, *parameter, docstring=None):
        """Erstellt eine eigenständige Funktion"""
        with open(f"{self.paketname}/{self.dateiname}", "a") as f:
            f.write(f"\ndef {funktionname}({', '.join(parameter)}):\n")
            if docstring:
                f.write(f"    \"\"\"{docstring}\"\"\"\n")
            for line in code_lines:
                f.write(f"    {line}\n")