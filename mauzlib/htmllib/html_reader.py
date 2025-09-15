import webbrowser
import os
from bs4 import BeautifulSoup
from pprint import pprint

class HTMLRunner:
    def __init__(self, filename):
        self.filename = filename

    def open(self):
        """Öffnet die HTML-Datei im Standardbrowser"""
        path = os.path.abspath(self.filename)
        webbrowser.open_new_tab("file://" + path)


class HTMLReader:
    def __init__(self, filename):
        self.filename = filename

    def _get_soup(self):
        with open(self.filename, "r", encoding="utf-8") as f:
            return BeautifulSoup(f.read(), "html.parser")

    def read_dict(self):
        """Liest den HTML-Inhalt strukturiert als Dictionary"""
        soup = self._get_soup()

        data = {
            "headings": [h.get_text() for h in soup.find_all([f"h{i}" for i in range(1, 7)])],
            "paragraphs": [p.get_text() for p in soup.find_all("p")],
            "links": [{"url": a.get("href"), "text": a.get_text()} for a in soup.find_all("a")],
            "images": [{"src": img.get("src"), "alt": img.get("alt", "")} for img in soup.find_all("img")],
            "lists": [
                [li.get_text() for li in ul.find_all("li")]
                for ul in soup.find_all(["ul", "ol"])
            ]
        }
        return pprint(data)
