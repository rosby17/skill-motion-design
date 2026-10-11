#!/usr/bin/env python3
"""Fabrique et publie la version PUBLIQUE (anonymisée) du skill, à partir de la version privée.

Usage : python3 outils/publier-public.py [--sans-push]
- copie les fichiers suivis par git (HEAD) dans ../motion-design-skill, SAUF les fichiers privés ;
- remplace README.md, JOURNAL.md et projets/CATALOGUE.md par leurs versions publiques (prive/public/) ;
- refuse de publier si un mot de prive/mots-interdits.txt apparaît (noms de clients, identifiants de voix, chemins personnels) ;
- commit puis push du dépôt public (rosby17/motion-design-skill)."""
import os, re, shutil, subprocess, sys, tarfile, io

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIBLE = os.path.join(os.path.dirname(ICI), "motion-design-skill")
PRIVES = ("outils/publier-public.py", "prive/REGLAGES.md", "prive/racines.txt", "prive/mots-interdits.txt", "prive/public/", "outils/derniere-recolte.txt",
          "README.md", "JOURNAL.md", "projets/CATALOGUE.md")
PUBLICS = {"prive/public/README.md": "README.md", "prive/public/JOURNAL.md": "JOURNAL.md", "prive/public/CATALOGUE.md": "projets/CATALOGUE.md"}


def prive(nom):
    return any(nom == p or (p.endswith("/") and nom.startswith(p)) for p in PRIVES)


def interdits():
    with open(os.path.join(ICI, "prive", "mots-interdits.txt"), encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]


def main():
    os.makedirs(CIBLE, exist_ok=True)
    for n in os.listdir(CIBLE):                     # on repart de zéro, sauf l'historique git du dépôt public
        if n != ".git":
            p = os.path.join(CIBLE, n)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    archive = subprocess.run(["git", "-C", ICI, "archive", "HEAD"], capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as t:
        for m in t.getmembers():
            if m.isfile() and not prive(m.name):
                t.extract(m, CIBLE)
    for src, dst in PUBLICS.items():
        os.makedirs(os.path.dirname(os.path.join(CIBLE, dst)) or CIBLE, exist_ok=True)
        shutil.copy(os.path.join(ICI, src), os.path.join(CIBLE, dst))
    trouves = []
    mots = interdits()
    for d, _, fichiers in os.walk(CIBLE):
        if "/.git" in d:
            continue
        for f in fichiers:
            p = os.path.join(d, f)
            try:
                texte = open(p, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError):
                continue
            for mot in mots:
                for i in [m.start() for m in re.finditer(re.escape(mot), texte, re.I)]:
                    if re.fullmatch(r"\w+", mot) and ((i > 0 and texte[i - 1].isalnum()) or (i + len(mot) < len(texte) and texte[i + len(mot)].isalnum())):
                        continue                    # « eem » dans « reemploi » : pas un nom de client
                    trouves.append(f"{os.path.relpath(p, CIBLE)} : « {mot} » → …{texte[max(0, i - 40):i + 40]!r}…")
    if trouves:
        print("PUBLICATION REFUSÉE : mots interdits trouvés :\n" + "\n".join(trouves[:40]))
        sys.exit(1)
    print("Version publique prête :", CIBLE)
    if "--sans-push" in sys.argv:
        return
    g = lambda *a: subprocess.run(["git", "-C", CIBLE, *a], check=True)
    if not os.path.isdir(os.path.join(CIBLE, ".git")):
        g("init", "-q", "-b", "main")
    g("add", "-A")
    if subprocess.run(["git", "-C", CIBLE, "diff", "--cached", "--quiet"]).returncode == 0:
        print("Rien de nouveau à publier.")
        return
    g("commit", "-q", "-m", "Mise à jour du skill motion design")
    g("push", "-q", "origin", "main")
    print("Publié.")


if __name__ == "__main__":
    main()
