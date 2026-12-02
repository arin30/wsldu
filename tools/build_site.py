"""Build the project website (GitHub Pages) into site/: site/index.html (en) and site/fr/index.html.

    python3 tools/build_site.py

Design notes (kewos-ui-craft / unslop direction):
  product   a free tool that finds what fills the WSL disk, cleans it and gives the space back to Windows
  character exact, reassuring, candid
  world     storage instruments: block maps of a defragmenter, partition gauges, terminal output
  moment    the hero block map of ext4.vhdx, before and after compaction
  signature the hatched "air": space Windows still pays for although Linux no longer uses it
"""
import html
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "https://github.com/koffijoel/wsldu"
PATREON = "https://www.patreon.com/koffijoel"
INSTALL = "curl -fsSL https://raw.githubusercontent.com/koffijoel/wsldu/main/install.sh | sh"

BLOCKS, USED, AFTER = 128, 49, 51          # 1 block = 1 GB: a 128 GB ext4.vhdx holding 49 GB of data


def version():
    with open(os.path.join(ROOT, "wsldu", "__init__.py"), encoding="utf-8") as f:
        return re.search(r'__version__ = "(.+?)"', f.read()).group(1)


T = {
    "en": dict(
        title="wsldu: give your WSL disk space back to Windows",
        desc="Find what fills your WSL disk, clean it up, and compact ext4.vhdx so Windows gets the space back. "
             "Terminal UI, web UI, Docker aware, AI-agent ready. Free and open source.",
        nav=["Why", "Features", "Compaction", "AI mode", "Install"], menu="Menu", skip="Skip to content",
        kicker="Free and open source · v{v} · WSL 2",
        h1a="You deleted 40 GB in WSL", h1b="Windows got 0 back",
        lead="WSL keeps Linux in a virtual disk that grows but never shrinks. wsldu finds what fills it, "
             "cleans it safely, and compacts the disk so the space really returns to Windows.",
        cta="Install", cta2="View on GitHub", copy="Copy", copied="Copied", gb="GB",
        map_title="ext4.vhdx on C:", map_before="Today", map_after="After wsldu --compact",
        map_used="Used by Linux", map_air="Empty, still taking space on C:", map_back="Back on C:",
        map_cap_before="1 block = 1 GB · the file weighs 128 GB for 49 GB of data",
        map_cap_after="The file now weighs 51 GB · 77 GB are free again on C:",
        why_h="Why your C: drive stays full",
        why=[("Linux uses 49 GB", "You cleaned up node_modules, Docker images and caches. Inside WSL, df looks great."),
             ("The .vhdx still weighs 128 GB", "The ext4.vhdx file on Windows never shrinks on its own. The freed blocks stay inside it, as air."),
             ("Compaction removes the air", "fstrim, wsl --shutdown, then Optimize-VHD or diskpart as administrator. wsldu does all of it in one command.")],
        feat_h="Find it, clean it, give it back",
        feats=[("Explorer", "Size tree of any folder. Stays on the Linux disk, counts hard links once."),
               ("Regenerable folders", "node_modules, .venv, target, __pycache__… with their age, verified before being flagged."),
               ("Docker by project", "Images, containers and volumes mapped to the project folder they belong to."),
               ("About 30 cleanups", "apt, journald, pip, npm, pnpm, uv, cargo, go, gradle, Playwright, VS Code Server…"),
               ("Multi-select", "Tick files, folders and Docker objects across folders, delete them in one batch."),
               ("Virtual disks", "Every WSL and Docker Desktop .vhdx, and how much compaction will give back.")],
        shots=[("explorer", "Explorer"), ("clean", "Cleanup"), ("regen", "Regenerable"), ("disks", "Virtual disks")],
        comp_h="Compaction, as quiet as you want",
        comp_lead="Compaction needs administrator rights and stops WSL for a minute. Choose how much it may interrupt you.",
        comps=[("Interactive", "UAC + confirmation", "wsldu --compact", "A PowerShell window lists the disks and asks before doing anything."),
               ("Silent", "UAC only", "wsldu --compact --yes", "Hidden window, and a Windows notification with the result."),
               ("No prompt at all", "Approve once", "wsldu --install-task", "Afterwards --compact --yes runs through a locked-down scheduled task.")],
        comp_note="Docker Desktop is closed during the operation and restarted afterwards. Windows Home is supported through diskpart.",
        ai_h="AI mode: the agent proposes, you decide",
        ai_lead="Let Claude Code, Codex, Gemini CLI or any agent look at your disk. It never deletes anything: "
                "it writes a plan, and you approve each item.",
        ai_steps=[("1", "The agent reads", "wsldu --report --json --scan ~"),
                  ("2", "It writes a plan", "~/wsldu-plan.json, a reason for every item"),
                  ("3", "You review", "wsldu --apply plan.json  or  wsldu --web --plan plan.json")],
        ai_note="Every item is checked again before it is shown. System paths are refused. A plan cannot be applied without a human.",
        inst_h="Install in one line",
        inst_lead="A single 60 KB file. Only python3 is needed, and Ubuntu and Debian on WSL already have it.",
        inst_cmds=[("Install", INSTALL), ("Run", "wsldu          # terminal UI\nwsldu --web    # web UI"),
                   ("Update", "wsldu --update\n# or: pipx install wsldu")],
        inst_note="wsldu checks for a new release at most once a day and tells you. New versions are released automatically from main.",
        safe_h="Nothing is deleted behind your back",
        safe=["Every deletion asks first and shows the exact command.",
              "System paths, your home folder, ~/.ssh and Windows drives can never be deleted.",
              "The web UI listens on localhost only, with a random token per run.",
              "No dependencies, no telemetry. MIT licensed."],
        support="If wsldu saved your disk, you can support my work on Patreon.",
        foot="wsldu is free software, MIT licensed. Not affiliated with Microsoft.",
        other="Français", other_href="fr/",
    ),
    "fr": dict(
        title="wsldu : rends à Windows l'espace de ton disque WSL",
        desc="Trouve ce qui remplit ton disque WSL, fais le ménage et compacte ext4.vhdx pour que Windows récupère "
             "l'espace. Interface terminal et web, Docker, compatible agents IA. Libre et gratuit.",
        nav=["Pourquoi", "Fonctions", "Compactage", "Mode IA", "Installer"], menu="Menu", skip="Aller au contenu",
        kicker="Libre et gratuit · v{v} · WSL 2",
        h1a="Tu as supprimé 40 Go dans WSL", h1b="Windows n'en a récupéré aucun",
        lead="WSL garde Linux dans un disque virtuel qui grossit mais ne rétrécit jamais. wsldu trouve ce qui le "
             "remplit, fait le ménage sans risque, et compacte le disque pour que l'espace revienne vraiment à Windows.",
        cta="Installer", cta2="Voir sur GitHub", copy="Copier", copied="Copié", gb="Go",
        map_title="ext4.vhdx sur C:", map_before="Aujourd'hui", map_after="Après wsldu --compact",
        map_used="Utilisé par Linux", map_air="Vide, mais occupe toujours C:", map_back="Rendu à C:",
        map_cap_before="1 bloc = 1 Go · le fichier pèse 128 Go pour 49 Go de données",
        map_cap_after="Le fichier ne pèse plus que 51 Go · 77 Go sont à nouveau libres sur C:",
        why_h="Pourquoi ton disque C: reste plein",
        why=[("Linux utilise 49 Go", "Tu as supprimé node_modules, images Docker et caches. Dans WSL, df est parfait."),
             ("Le .vhdx pèse toujours 128 Go", "Le fichier ext4.vhdx côté Windows ne rétrécit jamais tout seul. Les blocs libérés y restent, comme de l'air."),
             ("Le compactage retire l'air", "fstrim, wsl --shutdown, puis Optimize-VHD ou diskpart en administrateur. wsldu fait tout en une commande.")],
        feat_h="Trouver, nettoyer, rendre",
        feats=[("Explorateur", "Arborescence des tailles de n'importe quel dossier. Reste sur le disque Linux, compte les liens physiques une fois."),
               ("Dossiers régénérables", "node_modules, .venv, target, __pycache__… avec leur âge, vérifiés avant d'être signalés."),
               ("Docker par projet", "Images, conteneurs et volumes rattachés au dossier du projet concerné."),
               ("Une trentaine de nettoyages", "apt, journald, pip, npm, pnpm, uv, cargo, go, gradle, Playwright, VS Code Server…"),
               ("Sélection multiple", "Coche fichiers, dossiers et objets Docker dans plusieurs dossiers, supprime-les en un lot."),
               ("Disques virtuels", "Chaque .vhdx WSL et Docker Desktop, et ce que le compactage va rendre.")],
        shots=[("explorer", "Explorateur"), ("clean", "Nettoyage"), ("regen", "Régénérables"), ("disks", "Disques virtuels")],
        comp_h="Le compactage, aussi discret que tu veux",
        comp_lead="Le compactage demande les droits administrateur et arrête WSL une minute. Choisis à quel point il peut t'interrompre.",
        comps=[("Interactif", "UAC + confirmation", "wsldu --compact", "Une fenêtre PowerShell liste les disques et demande avant d'agir."),
               ("Silencieux", "UAC seulement", "wsldu --compact --yes", "Fenêtre cachée, et une notification Windows avec le résultat."),
               ("Aucune invite", "Une seule validation", "wsldu --install-task", "Ensuite --compact --yes passe par une tâche planifiée verrouillée.")],
        comp_note="Docker Desktop est fermé pendant l'opération puis relancé. Windows Famille est supporté via diskpart.",
        ai_h="Mode IA : l'agent propose, tu décides",
        ai_lead="Laisse Claude Code, Codex, Gemini CLI ou n'importe quel agent analyser ton disque. Il ne supprime "
                "jamais rien : il écrit un plan, et tu valides chaque élément.",
        ai_steps=[("1", "L'agent lit", "wsldu --report --json --scan ~"),
                  ("2", "Il écrit un plan", "~/wsldu-plan.json, une raison par élément"),
                  ("3", "Tu valides", "wsldu --apply plan.json  ou  wsldu --web --plan plan.json")],
        ai_note="Chaque élément est revérifié avant affichage. Les chemins système sont refusés. Impossible d'appliquer un plan sans humain.",
        inst_h="Installation en une ligne",
        inst_lead="Un seul fichier de 60 Ko. Seul python3 est requis, et il est déjà présent sur Ubuntu et Debian dans WSL.",
        inst_cmds=[("Installer", INSTALL), ("Lancer", "wsldu          # interface terminal\nwsldu --web    # interface web"),
                   ("Mettre à jour", "wsldu --update\n# ou : pipx install wsldu")],
        inst_note="wsldu vérifie au plus une fois par jour si une nouvelle version existe et te prévient. Les versions sont publiées automatiquement depuis main.",
        safe_h="Rien n'est supprimé dans ton dos",
        safe=["Chaque suppression demande confirmation et affiche la commande exacte.",
              "Les chemins système, ton dossier home, ~/.ssh et les lecteurs Windows ne peuvent jamais être supprimés.",
              "L'interface web n'écoute qu'en local, avec un jeton aléatoire à chaque lancement.",
              "Aucune dépendance, aucune télémétrie. Licence MIT."],
        support="Si wsldu a sauvé ton disque, tu peux soutenir mon travail sur Patreon.",
        foot="wsldu est un logiciel libre sous licence MIT. Non affilié à Microsoft.",
        other="English", other_href="../",
    ),
}

ICONS = [
    '<path d="M3 6h18M3 12h12M3 18h7"/>',
    '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
    '<path d="M3 13h4v-4H3zM8 13h4v-4H8zM13 13h4v-4h-4zM8 8h4V4H8z"/><path d="M2 15c2.5 5 15 5.5 20-1"/>',
    '<path d="M4 7h16M10 7V4h4v3M6 7l1 13h10l1-13"/>',
    '<rect x="3" y="3" width="7" height="7" rx="1.5"/><path d="m5 6.5 1.5 1.5L9 5.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><path d="M14 17h7M3 17h7"/>',
    '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h2M7 13h2M12 9h5M12 13h5M7 17h10"/>',
]

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="8" fill="var(--accent)"/>'
        '<path d="M9 21V11M14 21v-6M19 21v-3M24 21v-8" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')


def e(s):
    return html.escape(s, quote=True)


def block_map():
    """128 slots. Before: data scattered with holes (air). After: data packed, the rest given back."""
    used = {(i * 53 + 7) % BLOCKS for i in range(USED)}
    cells = []
    for i in range(BLOCKS):
        before = "u" if i in used else "a"
        after = "u" if i < AFTER else "g"
        cells.append(f'<i class="b {before}0 {after}1" style="--i:{i}"></i>')
    return "".join(cells)


def page(lang):
    t = T[lang]
    v = version()
    img = "img/" if lang == "en" else "../img/"
    css = "style.css" if lang == "en" else "../style.css"
    ids = ["why", "features", "compaction", "ai", "install"]
    nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in zip(ids, t["nav"]))
    why = "".join(f'<div class="step"><span class="num">{n + 1}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                  for n, (h, p) in enumerate(t["why"]))
    feats = "".join(f'<li><svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg>'
                    f'<div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>' for i, (h, p) in enumerate(t["feats"]))
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if n == 0 else "false"}" '
                   f'data-shot="{k}">{e(label)}</button>' for n, (k, label) in enumerate(t["shots"]))
    shots = "".join(f'<img src="{img}{lang}-{k}.png" alt="{e(label)}" width="1280" height="860" loading="lazy" '
                    f'data-shot="{k}"{"" if n == 0 else " hidden"}>' for n, (k, label) in enumerate(t["shots"]))
    comps = "".join(f'<div class="card mode"><p class="meta">{e(tag)}</p><h3>{e(h)}</h3>'
                    f'<code>{e(c)}</code><p>{e(p)}</p></div>' for h, tag, c, p in t["comps"])
    steps = "".join(f'<div class="ai-step"><span class="num">{n}</span><div><h3>{e(h)}</h3><code>{e(c)}</code></div></div>'
                    for n, h, c in t["ai_steps"])
    cmds = "".join(f'<div class="cmd"><div class="cmd-h"><span>{e(h)}</span><button class="copy" type="button" '
                   f'data-copy="{e(c)}">{e(t["copy"])}</button></div><pre><code>{e(c)}</code></pre></div>'
                   for h, c in t["inst_cmds"])
    safe = "".join(f"<li>{e(s)}</li>" for s in t["safe"])
    gb = t["gb"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="https://koffijoel.github.io/wsldu/img/en-disks.png">
<link rel="alternate" hreflang="en" href="https://koffijoel.github.io/wsldu/">
<link rel="alternate" hreflang="fr" href="https://koffijoel.github.io/wsldu/fr/">
<link rel="icon" href="{img}favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#f7f8f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e1013" media="(prefers-color-scheme: dark)">
<link rel="stylesheet" href="{css}">
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
<header class="top"><div class="wrap top-in">
  <a class="brand" href="#">{LOGO}<span>wsldu</span></a>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a class="nav-lang" href="{t["other_href"]}">{e(t["other"])}</a></nav>
  <div class="top-act"><a class="lang" href="{t["other_href"]}">{e(t["other"])}</a>
    <a class="btn small" href="{REPO}">GitHub</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{e(t["menu"])}">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div>
</div></header>
<main id="main">
<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <p class="kicker">{e(t["kicker"].format(v=v))}</p>
    <h1>{e(t["h1a"])}<br><span class="hl">{e(t["h1b"])}</span></h1>
    <p class="lead">{e(t["lead"])}</p>
    <div class="cta"><a class="btn" href="#install">{e(t["cta"])}</a><a class="btn ghost" href="{REPO}">{e(t["cta2"])}</a></div>
    <div class="oneliner"><code>{e(INSTALL)}</code><button class="copy" type="button" data-copy="{e(INSTALL)}">{e(t["copy"])}</button></div>
  </div>
  <figure class="vhdx" data-state="before">
    <div class="vhdx-head">
      <p class="vhdx-title">{e(t["map_title"])}</p>
      <div class="seg" role="group" aria-label="{e(t["map_title"])}">
        <button type="button" aria-pressed="true" data-state="before">{e(t["map_before"])}</button>
        <button type="button" aria-pressed="false" data-state="after">{e(t["map_after"])}</button>
      </div>
    </div>
    <p class="vhdx-size"><span class="sz s0">128 {gb}</span><span class="sz s1">51 {gb}</span></p>
    <div class="blocks" aria-hidden="true">{block_map()}</div>
    <ul class="legend">
      <li><i class="b u0"></i>{e(t["map_used"])} <b>49 {gb}</b></li>
      <li class="l0"><i class="b a0"></i>{e(t["map_air"])} <b>79 {gb}</b></li>
      <li class="l1"><i class="b g1"></i>{e(t["map_back"])} <b class="ok">77 {gb}</b></li>
    </ul>
    <figcaption><span class="c0">{e(t["map_cap_before"])}</span><span class="c1">{e(t["map_cap_after"])}</span></figcaption>
  </figure>
</div>
<div class="wrap shot-hero"><img src="{img}{lang}-disks.png" alt="wsldu web UI" width="1280" height="860"></div>
</section>

<section id="why" class="band"><div class="wrap">
  <h2>{e(t["why_h"])}</h2><div class="steps">{why}</div>
</div></section>

<section id="features" class="band alt"><div class="wrap">
  <h2>{e(t["feat_h"])}</h2>
  <div class="feat">
    <ul class="feat-list">{feats}</ul>
    <div class="viewer"><div class="tabs" role="tablist">{tabs}</div><div class="frame">{shots}</div></div>
  </div>
</div></section>

<section id="compaction" class="band"><div class="wrap">
  <h2>{e(t["comp_h"])}</h2><p class="sub">{e(t["comp_lead"])}</p>
  <div class="grid three">{comps}</div><p class="note">{e(t["comp_note"])}</p>
</div></section>

<section id="ai" class="band alt"><div class="wrap ai">
  <div><h2>{e(t["ai_h"])}</h2><p class="sub">{e(t["ai_lead"])}</p>{steps}<p class="note">{e(t["ai_note"])}</p></div>
  <img src="{img}{lang}-plan.png" alt="" loading="lazy" width="1280" height="860">
</div></section>

<section id="install" class="band"><div class="wrap">
  <h2>{e(t["inst_h"])}</h2><p class="sub">{e(t["inst_lead"])}</p>
  <div class="cmds">{cmds}</div><p class="note">{e(t["inst_note"])}</p>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>{e(t["safe_h"])}</h2><ul class="checks">{safe}</ul>
  <p class="support"><a href="{PATREON}">{e(t["support"])}</a></p>
</div></section>
</main>
<footer><div class="wrap foot">{LOGO}<p>{e(t["foot"])}</p><a href="{REPO}">GitHub</a><a href="{REPO}/releases">Releases</a>
<a href="https://pypi.org/project/wsldu/">PyPI</a><a href="{PATREON}">Patreon</a><a href="{t["other_href"]}">{e(t["other"])}</a></div></footer>
<script>
document.querySelectorAll(".copy").forEach(function (b) {{
  b.addEventListener("click", function () {{
    navigator.clipboard.writeText(b.dataset.copy).then(function () {{
      var old = b.textContent; b.textContent = "{e(t["copied"])}"; setTimeout(function () {{ b.textContent = old; }}, 1500);
    }});
  }});
}});
var map = document.querySelector(".vhdx");
map.querySelectorAll(".seg button").forEach(function (b) {{
  b.addEventListener("click", function () {{
    map.dataset.state = b.dataset.state;
    map.querySelectorAll(".seg button").forEach(function (o) {{ o.setAttribute("aria-pressed", String(o === b)); }});
  }});
}});
document.querySelectorAll(".viewer .tabs button").forEach(function (b, n, all) {{
  b.addEventListener("click", function () {{
    all.forEach(function (o) {{ o.setAttribute("aria-selected", String(o === b)); }});
    document.querySelectorAll(".viewer img").forEach(function (im) {{ im.hidden = im.dataset.shot !== b.dataset.shot; }});
  }});
}});
var menu = document.querySelector(".menu-btn"), nav = document.getElementById("nav");
menu.addEventListener("click", function () {{
  var open = menu.getAttribute("aria-expanded") !== "true";
  menu.setAttribute("aria-expanded", String(open)); nav.classList.toggle("open", open);
}});
nav.addEventListener("click", function (ev) {{
  if (ev.target.closest("a")) {{ menu.setAttribute("aria-expanded", "false"); nav.classList.remove("open"); }}
}});
</script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(SITE, "fr"), exist_ok=True)
    os.makedirs(os.path.join(SITE, "img"), exist_ok=True)
    for name in os.listdir(os.path.join(ROOT, "docs", "img")):
        shutil.copy(os.path.join(ROOT, "docs", "img", name), os.path.join(SITE, "img", name))
    with open(os.path.join(SITE, "img", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(LOGO.replace("var(--accent)", "#0f7b6c").replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    for lang, path in (("en", "index.html"), ("fr", "fr/index.html")):
        with open(os.path.join(SITE, path), "w", encoding="utf-8") as f:
            f.write(page(lang))
    open(os.path.join(SITE, ".nojekyll"), "w").close()
    print("site/ built")


if __name__ == "__main__":
    main()
