class SpracheExistiertNichtError(Exception):
    def __init__(self, sprache=None):
        self.sprache = sprache
    def __str__(self):
        if not self.sprache is None:
            return f"Sprache \"{self.sprache}\" existiert nicht"
        else:
            return ""
class SpracheNichtInstalliertError(Exception):
    def __init__(self, sprache=None):
        self.sprache = sprache
    def __str__(self):
        if not self.sprache is None:
            return f"{self.sprache} ist nicht installiert"
        else:
            return ""