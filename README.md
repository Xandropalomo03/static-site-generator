<h1 align="center">static-site-generator</h1>

<p align="center">
  Een kleine static site generator in Python: Markdown-bestanden met YAML-frontmatter worden via één
  Jinja2-template omgezet naar losse HTML-pagina's in <code>_site/</code>.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.12-blue.svg" alt="Python 3.12" />
</p>

---

## Waarom static-site-generator

Een website met een paar pagina's en blogposts heeft geen database of server-side code nodig. Toch
wil je de inhoud niet in losse HTML-bestanden met telkens dezelfde opmaak onderhouden.

Deze generator scheidt inhoud en opmaak: je schrijft pagina's en posts in Markdown met wat metadata
(titel, auteur, datum) bovenaan, en één HTML-template bepaalt hoe elke pagina eruitziet. Het script
leest de Markdown, zet die om naar HTML, vult de template in en schrijft het resultaat weg als
statische bestanden. Het project is gemaakt als schoolopdracht en is een leerproject rond Python,
bestandsverwerking en templating; de commitgeschiedenis volgt de opeenvolgende taken.

## Functionaliteit

| Onderdeel | Wat het doet |
|---|---|
| Markdown naar HTML | Zet de inhoud van elk `.md`-bestand om met de `markdown`-bibliotheek |
| Frontmatter | Leest `title`, `author` en `date` uit de YAML-kop met `python-frontmatter`; ontbreekt een veld, dan wordt `Geen titel` of `Onbekend` gebruikt |
| Template | Rendert elke pagina met `templates/base.html` (Jinja2) |
| Navigatie | Zet bovenaan elke pagina een lijst met links naar alle bestanden uit dezelfde map |
| Uitvoer | Schrijft per Markdown-bestand één `.html`-bestand naar `_site/` (de map wordt aangemaakt als ze niet bestaat) |

## Hoe het werkt

```mermaid
graph TB
    person(["Gebruiker<br/>Schrijft Markdown, draait main.py"])

    subgraph repo ["static-site-generator"]
        direction TB
        pages[("content/pages/<br/>Markdown-pagina's")]
        posts[("content/posts/<br/>Markdown-blogposts")]
        main["main.py<br/>Startpunt, verwerkt beide mappen"]
        gen["modules/functies.py<br/>html_generator()"]
        tpl["templates/base.html<br/>Jinja2-template"]
    end

    site[("_site/<br/>Gegenereerde HTML")]

    person -->|draait| main
    main -->|roept aan per map| gen
    gen -->|leest .md + frontmatter| pages
    gen -->|leest .md + frontmatter| posts
    gen -->|rendert met| tpl
    gen -->|schrijft .html| site

    classDef person fill:#08427b,color:#fff,stroke:#052e56
    classDef container fill:#438dd5,color:#fff,stroke:#2d6ca8
    classDef external fill:#7f8c8d,color:#fff,stroke:#606b6d

    class person person
    class pages,posts,main,gen,tpl container
    class site external
```

`main.py` roept `html_generator()` twee keer aan: eerst voor `content/pages`, daarna voor
`content/posts`. Per aanroep verzamelt de functie alle `.md`-bestanden in die map, haalt de
frontmatter eruit en zet de inhoud om naar HTML. Daarna bouwt ze een navigatielijst (bestandsnaam
zonder `.md` als linktekst) en rendert ze elk bestand met `base.html`. Het resultaat krijgt dezelfde
bestandsnaam met `.html` en komt in `_site/` terecht.

### Projectstructuur

| Pad | Inhoud |
|---|---|
| `main.py` | Startpunt; definieert de inhoudsmappen en roept de generator aan |
| `modules/functies.py` | `html_generator(folder_path)`: inlezen, omzetten, navigatie bouwen, renderen, wegschrijven |
| `templates/base.html` | De enige template: navigatie, kop met titel/auteur/datum, en de inhoud |
| `content/pages/` | Markdown-pagina's (nu: `about.md`) |
| `content/posts/` | Markdown-blogposts (nu: `static-site-generator.md`) |
| `_site/` | Uitvoermap, wordt gegenereerd en staat in `.gitignore` |

### Frontmatter

Elk Markdown-bestand begint met een YAML-kop. Alleen deze velden worden in de template gebruikt:

```markdown
---
title: "Mijn titel"
author: "Naam"
date: "2025-11-03"
---

# Inhoud in Markdown
```

Andere velden (zoals `tags` in de bestaande post) worden ingelezen maar niet gebruikt.

## Tech stack

| Laag | Technologie |
|---|---|
| Taal | Python 3.12 |
| Markdown-conversie | `markdown` |
| Frontmatter | `python-frontmatter` |
| Templating | Jinja2 |

## Gebruiken

Er is geen `requirements.txt`; de drie afhankelijkheden installeer je zelf met `pip`. De
`.gitignore` negeert een virtuele omgeving in `venv/` of `.venv/`.

```powershell
git clone https://github.com/Xandropalomo03/static-site-generator
cd static-site-generator
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux
pip install markdown python-frontmatter jinja2
python main.py
```

Draai `main.py` vanuit de hoofdmap van de repo: de paden naar `content/`, `templates/` en `_site/`
zijn relatief. Open daarna een bestand uit `_site/` in de browser.

Een nieuwe pagina of post toevoegen: zet een `.md`-bestand met frontmatter in `content/pages/` of
`content/posts/` en draai `main.py` opnieuw.

## Tests

Er zijn geen tests en er is geen CI.

## Bekende beperkingen

- De navigatie bevat alleen de bestanden uit dezelfde map: pagina's linken niet naar posts en
  omgekeerd.
- De linktekst in de navigatie is de bestandsnaam, niet de `title` uit de frontmatter. De volgorde
  hangt af van het bestandssysteem (`os.listdir`), er wordt niet gesorteerd.
- Pagina's en posts gaan naar dezelfde map `_site/`. Een pagina en een post met dezelfde
  bestandsnaam overschrijven elkaar.
- Oude bestanden in `_site/` worden niet opgeruimd; een verwijderd Markdown-bestand laat zijn
  `.html` staan.
