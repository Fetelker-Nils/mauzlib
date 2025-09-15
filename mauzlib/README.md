# **Mauzlib** - die Lib von Mauz

Übersicht der Pakete

- [htmllib](#htmllib)

## htmllib

### Die HTML-lib kann mit `from mauzlib.htmllib import *` oder `import mauzlib.htmllib as htmllib`

#### ein beispiel

```python
from mauzlib.htmllib import HTMLWriter, HTMLRunner, HTMLReader

with HTMLWriter("test.html") as html:
    html.add_heading("Dies ist eine testweb", level=1)
    html.add_link("https://www.chatgpt.com", "hier zu chatgpt")

runner = HTMLRunner("test.html")
runner.open()
```
