class HTMLWriter:
    def __init__(self, filename):
        self.filename = filename
        self.content = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.save()

    def add_heading(self, text, level=1):
        self.content.append(f"<h{level}>{text}</h{level}>")

    def add_paragraph(self, text):
        self.content.append(f"<p>{text}</p>")

    def add_link(self, url, text):
        self.content.append(f'<a href="{url}" target="_blank">{text}</a>')

    def add_image(self, src, alt="", width=None, height=None):
        size = ""
        if width:
            size += f' width="{width}"'
        if height:
            size += f' height="{height}"'
        self.content.append(f'<img src="{src}" alt="{alt}"{size}>')

    def add_list(self, items, ordered=False):
        tag = "ol" if ordered else "ul"
        html_items = "".join(f"<li>{item}</li>" for item in items)
        self.content.append(f"<{tag}>{html_items}</{tag}>")

    def save(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write("<!DOCTYPE html>\n<html>\n<head>\n")
            f.write("    <meta charset='utf-8'>\n")
            f.write(f"    <title>{self.filename}</title>\n")
            f.write("</head>\n<body>\n")
            for line in self.content:
                f.write("    " + line + "\n")
            f.write("</body>\n</html>")
