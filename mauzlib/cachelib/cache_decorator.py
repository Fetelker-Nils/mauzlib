class CacheDecorator:
    def __init__(self, max_size=None):
        self.cache = {}
        self.func = None
        self.max_size = max_size  # maximale Anzahl gespeicherter Einträge

    def __call__(self, func):
        self.func = func

        def cached_func(*args, **kwargs):
            # Key aus args + sortierten kwargs erstellen
            key = args + tuple(sorted(kwargs.items()))
            
            if key in self.cache:
                print("Ergebnis aus Cache")
                return self.cache[key]

            # Funktion ausführen
            result = self.func(*args, **kwargs)
            print("Ergebnis berechnet")
            
            # Cache-Eintrag speichern
            if self.max_size is not None and len(self.cache) >= self.max_size:
                # Ältesten Eintrag entfernen
                oldest_key = next(iter(self.cache))
                del self.cache[oldest_key]
            self.cache[key] = result

            return result

        # Cache-Funktion manuell erreichbar machen
        cached_func.clear_cache = self.clear_cache
        return cached_func

    def clear_cache(self):
        """Löscht alle gespeicherten Cache-Einträge"""
        self.cache.clear()
        print("Cache gelöscht")
