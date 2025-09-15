from .exception_translib import SpracheExistiertNichtError, SpracheNichtInstalliertError
import random


class SpracheRegistry:
    """
    Registry für alle geladenen Sprachen
    (Singleton-artig, globaler Speicher)
    """
    _installierte_sprachen = {}

    @classmethod
    def add(cls, code, sprache_obj):
        cls._installierte_sprachen[code] = sprache_obj

    @classmethod
    def get(cls, code):
        if code not in cls._installierte_sprachen:
            raise SpracheNichtInstalliertError(code)
        return cls._installierte_sprachen[code]

    @classmethod
    def liste(cls):
        return list(cls._installierte_sprachen.keys())


class Sprache:
    def __init__(self, ordner, sprache_code):
        self.ordner = ordner
        self.sprache_code = sprache_code
        self.woerter = None
        self.name = None

    def install(self):
        """
        Installiert die Sprache und lädt Wörter.
        """
        match self.sprache_code:
            case "de":
                from .deutsch import de_woerter
                self.woerter = de_woerter
                self.name = "Deutsch"

            case "en":
                from .englisch import en_words
                self.woerter = en_words
                self.name = "English"

            case _:
                raise SpracheExistiertNichtError(self.sprache_code)

        # registrieren
        SpracheRegistry.add(self.sprache_code, self)

    def get_words(self):
        """
        Gibt die Wörter zurück.
        """
        if self.woerter is None:
            raise SpracheNichtInstalliertError(self.sprache_code)
        return self.woerter

    def word_count(self):
        """
        Anzahl der Wörter.
        """
        return len(self.get_words())

    def random_word(self):
        """
        Gibt ein zufälliges Wort zurück.
        """
        return random.choice(list(self.get_words()))


def liste_sprachen():
    print("Verfuegbare Sprachen:")
    print("deutsch (de)")
    print("englisch (en)")

    print("\nInstallierte Sprachen:")
    for code in SpracheRegistry.liste():
        if not SpracheRegistry._installierte_sprachen == {}:
            sprache = SpracheRegistry.get(code)
            print(f"{sprache.name} ({code}) - {sprache.word_count()} Woerter")
        else:
            print("Keine Sprachen sind installiert")
            break
