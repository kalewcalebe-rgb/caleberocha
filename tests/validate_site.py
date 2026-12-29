from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.forms = []
        self.has_h1 = False
        self.has_lang = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.has_lang = attrs.get("lang") == "pt-BR"
        if attrs.get("id"):
            if attrs["id"] in self.ids:
                errors.append(f"ID duplicado: {attrs['id']}")
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "h1":
            self.has_h1 = True
        if tag == "form":
            self.forms.append(attrs)

html_path = ROOT / "index.html"
if not html_path.exists():
    errors.append("index.html não encontrado")
else:
    html = html_path.read_text(encoding="utf-8")
    parser = SiteParser()
    parser.feed(html)
    parser.close()
    if not parser.has_lang:
        errors.append("Idioma pt-BR ausente")
    if not parser.has_h1:
        errors.append("Página sem H1")
    for target in parser.links:
        if target.startswith("#") and target[1:] not in parser.ids:
            errors.append(f"Âncora sem destino: {target}")
        elif target and not target.startswith(("#", "https://", "http://", "mailto:", "tel:")):
            if not (ROOT / target.split("#", 1)[0]).exists():
                errors.append(f"Arquivo local não encontrado: {target}")
    for required in ('name="nome"', 'name="telefone"', 'name="solucao"', 'name="consentimento"'):
        if required not in html:
            errors.append(f"Campo obrigatório ausente: {required}")
    if "wa.me/5541988388951" not in html:
        errors.append("Destino comercial do WhatsApp não encontrado")
    if "Este site não armazena" not in html:
        errors.append("Aviso de transparência do formulário ausente")

for path in ("styles.css", "script.js", "privacidade.html", "README.md"):
    if not (ROOT / path).exists():
        errors.append(f"Arquivo obrigatório ausente: {path}")

if errors:
    print("FALHAS DE VALIDAÇÃO:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Validação estrutural concluída: arquivos, âncoras, campos de contato e transparência conferidos.")
