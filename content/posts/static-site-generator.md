---
title: "Mijn static site generator in Python"
author: "Xandro"
date: "2025-11-03"
tags: [python, static site, markdown, jinja]
---

# Mijn static site generator in Python

Ik ben begonnen aan een project waarbij ik een eigen static site generator met Python. Het doel is om Markdown-bestanden automatisch om te zetten naar HTML-pagina’s, inclusief metadata via YAML frontmatter.

## Wat doet mijn generator?

Mijn script leest `.md` bestanden uit de mappen `pages` en `posts`, haalt de frontmatter eruit, zet de inhoud om naar HTML en verwerkt dit via een Jinja-template. De gegenereerde HTML-bestanden worden opgeslagen in de map `_site`.

## Waarom een eigen SSG?

Een static site generator is snel, veilig en eenvoudig te hosten. Je hebt geen database nodig en je behoudt volledige controle over je content en structuur. Bovendien leer ik hierdoor meer over Python, bestandsverwerking en templating.

## Wat werkt er al?

* Markdown parser via de `markdown` bibliotheek
* YAML frontmatter uitlezen met `python-frontmatter`
* HTML genereren met Jinja2 templates
* Automatische opslag van HTML-bestanden in `_site/`
* Gescheiden functies voor conversie, templating en bestandsverwerking

Ik ben van plan om nog een overzichtspagina en navigatie toe te voegen, en uiteindelijk alles te publiceren via GitHub Pages.
