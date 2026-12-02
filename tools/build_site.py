"""Build the project website (GitHub Pages) into site/: site/index.html (en) and site/fr/index.html.

    python3 tools/build_site.py
"""
import html
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
REPO = "https://github.com/koffijoel/wsldu"
INSTALL = "curl -fsSL https://raw.githubusercontent.com/koffijoel/wsldu/main/install.sh | sh"


def version():
    with open(os.path.join(ROOT, "wsldu", "__init__.py"), encoding="utf-8") as f:
        return re.search(r'__version__ = "(.+?)"', f.read()).group(1)


T = {
    "en": dict(
        title="wsldu: give your WSL disk space back to Windows",
        desc="Find what fills your WSL disk, clean it up, and compact ext4.vhdx so Windows gets the space back. "
             "Terminal UI, web UI, Docker aware, AI-agent ready. Free and open source.",
        nav=["Why", "Features", "Compaction", "AI mode", "Install"],
        kicker="Free & open source · v{v} · for WSL 2",
        h1a="You deleted 40 GB in WSL.", h1b="Windows got 0 back.",
        lead="WSL stores Linux in a virtual disk that grows but never shrinks. wsldu finds what fills it, "
             "cleans it safely, and compacts the disk so the space really returns to Windows.",
        cta="Install", cta2="View on GitHub", copy="Copy", copied="Copied",
        meter_title="Ubuntu, as Windows sees it", m_used="used by Linux", m_file="ext4.vhdx on C:",
        m_after="after wsldu --compact", gb="GB",
        why_h="Why your C: drive stays full",
        why=[("Linux uses 49 GB", "You cleaned up: node_modules, Docker images, caches. Inside WSL, df looks great."),
             ("The .vhdx still weighs 128 GB", "The ext4.vhdx file on Windows never shrinks on its own. It keeps its largest size forever."),
             ("Compaction gives it back", "fstrim, wsl --shutdown, then Optimize-VHD or diskpart as administrator. wsldu does all of it in one command.")],
        feat_h="Everything you need to reclaim space",
        feats=[("Explorer", "WinDirStat-style size tree, stays on the Linux disk, handles hard links and bind mounts."),
               ("Regenerable folders", "node_modules, .venv, target, __pycache__… with their age, verified before being flagged."),
               ("Docker by project", "Images, containers and volumes mapped to the project folder they belong to."),
               ("~30 cleanups", "apt, journald, pip, npm, pnpm, uv, cargo, go, gradle, Playwright, HuggingFace, VS Code Server…"),
               ("Virtual disks", "Every WSL and Docker Desktop .vhdx, and exactly how much compaction will give back."),
               ("Two interfaces", "A fast terminal UI, or the same tool in your browser with wsldu --web.")],
        shots=[("en-explorer.png", "Explorer"), ("en-clean.png", "Cleanup catalogue"), ("en-regen.png", "Regenerable folders")],
        comp_h="Compaction, as quiet as you want",
        comp_lead="Compaction needs administrator rights and stops WSL for a minute. Pick your level of interruption.",
        comps=[("Interactive", "wsldu --compact", "UAC prompt, then a PowerShell window shows the disks and asks for confirmation."),
               ("Silent", "wsldu --compact --yes", "UAC prompt only. Hidden window, Windows notification with the result."),
               ("No prompt at all", "wsldu --install-task", "Approve once. Afterwards --compact --yes runs through a locked-down scheduled task.")],
        comp_note="Docker Desktop is closed during the operation and restarted afterwards. Windows Home is supported through diskpart.",
        ai_h="AI mode: the agent proposes, you decide",
        ai_lead="Let Claude Code, Codex, Gemini CLI or any agent look at your disk. It never deletes anything: "
                "it writes a plan, and you approve each item.",
        ai_steps=[("1", "The agent reads", "wsldu --report --json --scan ~"),
                  ("2", "It writes a plan", "~/wsldu-plan.json, with a reason for every item"),
                  ("3", "You review", "wsldu --apply plan.json  or  wsldu --web --plan plan.json")],
        ai_note="Every item is re-checked before being shown. System paths are refused. There is no way to apply a plan without a human.",
        inst_h="Install in one line",
        inst_lead="A single 60 KB file. Only python3 is needed, and Ubuntu and Debian on WSL already have it.",
        inst_cmds=[("Install", INSTALL), ("Run", "wsldu          # terminal UI\nwsldu --web    # web UI"),
                   ("Update", "wsldu --update")],
        inst_note="wsldu checks for a new release at most once a day and tells you. New versions are released automatically from main.",
        safe_h="Built to be trusted",
        safe=["Every deletion asks first and shows the exact command.",
              "System paths, your home folder, ~/.ssh and Windows drives can never be deleted.",
              "The web UI listens on localhost only, with a random token per run.",
              "No dependencies, no telemetry. MIT licensed."],
        foot="wsldu is free software, MIT licensed. Not affiliated with Microsoft.",
        other="Français", other_href="fr/",
    ),
    "fr": dict(
        title="wsldu : rends à Windows l'espace de ton disque WSL",
        desc="Trouve ce qui remplit ton disque WSL, fais le ménage et compacte ext4.vhdx pour que Windows récupère "
             "l'espace. Interface terminal et web, Docker, compatible agents IA. Libre et gratuit.",
        nav=["Pourquoi", "Fonctions", "Compactage", "Mode IA", "Installer"],
        kicker="Libre et gratuit · v{v} · pour WSL 2",
        h1a="Tu as supprimé 40 Go dans WSL.", h1b="Windows n'en a récupéré aucun.",
        lead="WSL stocke Linux dans un disque virtuel qui grossit mais ne rétrécit jamais. wsldu trouve ce qui le "
             "remplit, fait le ménage sans risque, et compacte le disque pour que l'espace revienne vraiment à Windows.",
        cta="Installer", cta2="Voir sur GitHub", copy="Copier", copied="Copié",
        meter_title="Ubuntu, vu par Windows", m_used="utilisé par Linux", m_file="ext4.vhdx sur C:",
        m_after="après wsldu --compact", gb="Go",
        why_h="Pourquoi ton disque C: reste plein",
        why=[("Linux utilise 49 Go", "Tu as fait le ménage : node_modules, images Docker, caches. Dans WSL, df est parfait."),
             ("Le .vhdx pèse toujours 128 Go", "Le fichier ext4.vhdx côté Windows ne rétrécit jamais tout seul. Il garde sa taille maximale."),
             ("Le compactage la rend", "fstrim, wsl --shutdown, puis Optimize-VHD ou diskpart en administrateur. wsldu fait tout en une commande.")],
        feat_h="Tout pour récupérer de la place",
        feats=[("Explorateur", "Arborescence des tailles façon WinDirStat, reste sur le disque Linux, gère liens physiques et montages."),
               ("Dossiers régénérables", "node_modules, .venv, target, __pycache__… avec leur âge, vérifiés avant d'être signalés."),
               ("Docker par projet", "Images, conteneurs et volumes rattachés au dossier du projet concerné."),
               ("~30 nettoyages", "apt, journald, pip, npm, pnpm, uv, cargo, go, gradle, Playwright, HuggingFace, VS Code Server…"),
               ("Disques virtuels", "Chaque .vhdx WSL et Docker Desktop, et exactement ce que le compactage va rendre."),
               ("Deux interfaces", "Une interface terminal rapide, ou le même outil dans ton navigateur avec wsldu --web.")],
        shots=[("fr-explorer.png", "Explorateur"), ("fr-clean.png", "Nettoyages"), ("fr-regen.png", "Dossiers régénérables")],
        comp_h="Le compactage, aussi discret que tu veux",
        comp_lead="Le compactage demande les droits administrateur et arrête WSL une minute. Choisis ton niveau d'interruption.",
        comps=[("Interactif", "wsldu --compact", "Invite UAC, puis une fenêtre PowerShell montre les disques et demande confirmation."),
               ("Silencieux", "wsldu --compact --yes", "Invite UAC seulement. Fenêtre cachée, notification Windows avec le résultat."),
               ("Aucune invite", "wsldu --install-task", "Une approbation, une seule fois. Ensuite --compact --yes passe par une tâche planifiée verrouillée.")],
        comp_note="Docker Desktop est fermé pendant l'opération puis relancé. Windows Famille est supporté via diskpart.",
        ai_h="Mode IA : l'agent propose, tu décides",
        ai_lead="Laisse Claude Code, Codex, Gemini CLI ou n'importe quel agent analyser ton disque. Il ne supprime "
                "jamais rien : il écrit un plan, et tu valides chaque élément.",
        ai_steps=[("1", "L'agent lit", "wsldu --report --json --scan ~"),
                  ("2", "Il écrit un plan", "~/wsldu-plan.json, avec une raison pour chaque élément"),
                  ("3", "Tu valides", "wsldu --apply plan.json  ou  wsldu --web --plan plan.json")],
        ai_note="Chaque élément est revérifié avant affichage. Les chemins système sont refusés. Impossible d'appliquer un plan sans humain.",
        inst_h="Installation en une ligne",
        inst_lead="Un seul fichier de 60 Ko. Seul python3 est requis, et il est déjà présent sur Ubuntu et Debian dans WSL.",
        inst_cmds=[("Installer", INSTALL), ("Lancer", "wsldu          # interface terminal\nwsldu --web    # interface web"),
                   ("Mettre à jour", "wsldu --update")],
        inst_note="wsldu vérifie au plus une fois par jour si une nouvelle version existe et te prévient. Les versions sont publiées automatiquement depuis main.",
        safe_h="Conçu pour inspirer confiance",
        safe=["Chaque suppression demande confirmation et affiche la commande exacte.",
              "Les chemins système, ton dossier home, ~/.ssh et les lecteurs Windows ne peuvent jamais être supprimés.",
              "L'interface web n'écoute qu'en local, avec un jeton aléatoire à chaque lancement.",
              "Aucune dépendance, aucune télémétrie. Licence MIT."],
        foot="wsldu est un logiciel libre sous licence MIT. Non affilié à Microsoft.",
        other="English", other_href="../",
    ),
}

ICONS = [
    '<path d="M3 7h18M3 12h18M3 17h10"/>',
    '<path d="M4 4v6h6M20 20v-6h-6"/><path d="M5.5 15A7 7 0 0 0 18 17M18.5 9A7 7 0 0 0 6 7"/>',
    '<rect x="3" y="10" width="4" height="4"/><rect x="8" y="10" width="4" height="4"/><rect x="13" y="10" width="4" height="4"/><rect x="8" y="5" width="4" height="4"/><path d="M2 15c2 4 14 5 19-1"/>',
    '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 17h8M8 13h8"/>',
    '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M7 21h10M8 9l3 2-3 2M13 13h3"/>',
]

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="2" y="2" width="28" height="28" rx="8" fill="var(--accent)"/>'
        '<path d="M9 21V11M14 21v-6M19 21v-3M24 21v-8" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')


def e(s):
    return html.escape(s, quote=True)


def page(lang):
    t = T[lang]
    v = version()
    img = "img/" if lang == "en" else "../img/"
    css = "style.css" if lang == "en" else "../style.css"
    ids = ["why", "features", "compaction", "ai", "install"]
    nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in zip(ids, t["nav"]))
    why = "".join(f'<div class="step"><span class="num">{n + 1}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                  for n, (h, p) in enumerate(t["why"]))
    feats = "".join(f'<div class="card"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg>'
                    f'<h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (h, p) in enumerate(t["feats"]))
    shots = "".join(f'<figure><img src="{img}{f}" alt="{e(a)}" loading="lazy" width="1280" height="860">'
                    f'<figcaption>{e(a)}</figcaption></figure>' for f, a in t["shots"])
    comps = "".join(f'<div class="card mode"><span class="lvl">{"●" * (3 - i)}{"○" * i}</span><h3>{e(h)}</h3>'
                    f'<code>{e(c)}</code><p>{e(p)}</p></div>' for i, (h, c, p) in enumerate(t["comps"]))
    steps = "".join(f'<div class="ai-step"><span class="num">{n}</span><div><h3>{e(h)}</h3><code>{e(c)}</code></div></div>'
                    for n, h, c in t["ai_steps"])
    cmds = "".join(f'<div class="cmd"><div class="cmd-h"><span>{e(h)}</span><button class="copy" type="button" '
                   f'data-copy="{e(c)}">{e(t["copy"])}</button></div><pre><code>{e(c)}</code></pre></div>'
                   for h, c in t["inst_cmds"])
    safe = "".join(f"<li>{e(s)}</li>" for s in t["safe"])
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="https://koffijoel.github.io/wsldu/img/en-disks.png">
<link rel="alternate" hreflang="en" href="https://koffijoel.github.io/wsldu/">
<link rel="alternate" hreflang="fr" href="https://koffijoel.github.io/wsldu/fr/">
<link rel="icon" href="{img}favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0f7b6c">
<link rel="stylesheet" href="{css}">
</head>
<body>
<header class="top"><div class="wrap top-in">
  <a class="brand" href="#">{LOGO}<span>wsldu</span></a>
  <nav class="nav">{nav}</nav>
  <div class="top-act"><a class="lang" href="{t["other_href"]}">{e(t["other"])}</a>
  <a class="btn small" href="{REPO}">GitHub</a></div>
</div></header>
<main>
<section class="hero"><div class="wrap hero-in">
  <div class="hero-text">
    <p class="kicker">{e(t["kicker"].format(v=v))}</p>
    <h1>{e(t["h1a"])}<br><span class="hl">{e(t["h1b"])}</span></h1>
    <p class="lead">{e(t["lead"])}</p>
    <div class="cta"><a class="btn" href="#install">{e(t["cta"])}</a><a class="btn ghost" href="{REPO}">{e(t["cta2"])}</a></div>
    <div class="oneliner"><code>{e(INSTALL)}</code><button class="copy" type="button" data-copy="{e(INSTALL)}">{e(t["copy"])}</button></div>
  </div>
  <div class="meter" aria-label="{e(t["meter_title"])}">
    <p class="meter-t">{e(t["meter_title"])}</p>
    <div class="bar-row"><span>{e(t["m_used"])}</span><b>49 {t["gb"]}</b></div>
    <div class="bar"><i style="width:38%"></i></div>
    <div class="bar-row"><span>{e(t["m_file"])}</span><b>128 {t["gb"]}</b></div>
    <div class="bar warn"><i style="width:100%"></i></div>
    <div class="bar-row"><span>{e(t["m_after"])}</span><b class="ok">51 {t["gb"]}</b></div>
    <div class="bar ok"><i class="grow" style="width:40%"></i></div>
    <p class="gain">+77 {t["gb"]} → C:</p>
  </div>
</div>
<div class="wrap shot-hero"><img src="{img}{lang}-disks.png" alt="wsldu web UI" width="1280" height="860"></div>
</section>

<section id="why" class="band"><div class="wrap">
  <h2>{e(t["why_h"])}</h2><div class="steps">{why}</div>
</div></section>

<section id="features" class="band alt"><div class="wrap">
  <h2>{e(t["feat_h"])}</h2><div class="grid">{feats}</div>
  <div class="shots">{shots}</div>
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
</div></section>
</main>
<footer><div class="wrap foot">{LOGO}<p>{e(t["foot"])}</p><a href="{REPO}">GitHub</a><a href="{REPO}/releases">Releases</a><a href="https://www.patreon.com/koffijoel">Patreon</a>
<a href="{t["other_href"]}">{e(t["other"])}</a></div></footer>
<script>
document.querySelectorAll(".copy").forEach(function (b) {{
  b.addEventListener("click", function () {{
    navigator.clipboard.writeText(b.dataset.copy).then(function () {{
      var old = b.textContent; b.textContent = "{e(t["copied"])}"; setTimeout(function () {{ b.textContent = old; }}, 1500);
    }});
  }});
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
