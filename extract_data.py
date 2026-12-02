#!/usr/bin/env python3
"""Extracts all keyboard shortcuts from the Notion export into data.js & data.json."""

import csv
import html
import json
import os
import re
from html.parser import HTMLParser

EXPORT_BASE = os.path.expanduser("~/Downloads/keyboard notion/KEYBOARD SHORTCUTS/Sem título")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


class NotionTableParser(HTMLParser):
    """Parses Notion HTML tables with rowspan/colspan support and preceding headings."""

    def __init__(self):
        super().__init__()
        self.events = []
        self.in_heading = None
        self.heading_buf = []
        self.in_table = False
        self.in_row = False
        self.in_cell = False
        self.cell_buf = []
        self.cell_attrs = {}
        self.cur_table = []
        self.cur_row = []
        self.skip_style = False

    def handle_starttag(self, tag, attrs):
        attrs_d = dict(attrs)
        if tag == "style":
            self.skip_style = True
            return
        if tag in ("h1", "h2", "h3") and not self.in_table:
            self.in_heading = tag
            self.heading_buf = []
        elif tag == "table":
            self.in_table = True
            self.cur_table = []
        elif tag == "tr" and self.in_table:
            self.in_row = True
            self.cur_row = []
        elif tag in ("td", "th") and self.in_row:
            self.in_cell = True
            self.cell_buf = []
            self.cell_attrs = {
                "rowspan": int(attrs_d.get("rowspan", 1)),
                "colspan": int(attrs_d.get("colspan", 1)),
            }
        elif tag == "br" and self.in_cell:
            self.cell_buf.append(" / ")
        elif tag == "code" and self.in_cell:
            pass

    def handle_endtag(self, tag):
        if tag == "style":
            self.skip_style = False
            return
        if tag == self.in_heading:
            txt = html.unescape(" ".join("".join(self.heading_buf).split())).strip()
            if txt:
                self.events.append(("heading", txt))
            self.in_heading = None
        elif tag in ("td", "th") and self.in_cell:
            self.in_cell = False
            txt = html.unescape(" ".join("".join(self.cell_buf).split())).strip()
            self.cur_row.append((txt, self.cell_attrs["rowspan"], self.cell_attrs["colspan"]))
        elif tag == "tr" and self.in_row:
            self.in_row = False
            if self.cur_row:
                self.cur_table.append(self.cur_row)
        elif tag == "table" and self.in_table:
            self.in_table = False
            self.events.append(("table", normalize_table(self.cur_table)))

    def handle_data(self, data):
        if self.skip_style:
            return
        if self.in_heading:
            self.heading_buf.append(data)
        elif self.in_cell:
            self.cell_buf.append(data)


def normalize_table(raw_rows):
    """Expands rowspan/colspan into a uniform 2D list of strings."""
    grid = []
    pending = {}  # (r, c) -> text
    for r_idx, row in enumerate(raw_rows):
        out_row = []
        c_idx = 0
        cell_i = 0
        while cell_i < len(row) or (r_idx, c_idx) in pending:
            if (r_idx, c_idx) in pending:
                out_row.append(pending.pop((r_idx, c_idx)))
                c_idx += 1
            else:
                txt, rs, cs = row[cell_i]
                cell_i += 1
                for dc in range(cs):
                    out_row.append(txt)
                    for dr in range(1, rs):
                        pending[(r_idx + dr, c_idx + dc)] = txt
                c_idx += cs
        grid.append(out_row)
    return grid


def parse_html_tables(rel_path):
    full = os.path.join(EXPORT_BASE, rel_path)
    with open(full, encoding="utf-8") as f:
        p = NotionTableParser()
        p.feed(f.read())
    # Skip the first metadata table (Criado em / Tags)
    results = []
    cur_heading = None
    table_idx = 0
    for kind, val in p.events:
        if kind == "heading":
            cur_heading = val
        elif kind == "table":
            if table_idx == 0 and val and len(val[0]) >= 2 and val[0][0] == "Criado em":
                table_idx += 1
                continue
            results.append((cur_heading, val))
            table_idx += 1
    return results


def parse_simple_platform(rel_path, default_cat="Geral"):
    items = []
    for heading, table in parse_html_tables(rel_path):
        if not table or len(table) < 2:
            continue
        cat = heading or default_cat
        for row in table[1:]:
            action = row[0].strip() if len(row) > 0 else ""
            shortcut = row[1].strip() if len(row) > 1 else ""
            if not action and not shortcut:
                continue
            # Category separator row (e.g. Google Drive / Google Photos)
            if action and not shortcut:
                cat = action
                continue
            items.append({
                "action": action,
                "shortcut": shortcut,
                "category": cat,
            })
    return items


def parse_telegram(rel_path):
    items = []
    for _, table in parse_html_tables(rel_path):
        if not table or len(table) < 2:
            continue
        cur_cat = "Geral"
        for row in table[1:]:
            if len(row) >= 4 and row[3].strip():
                if row[0].strip():
                    cur_cat = row[0].strip()
                action = row[1].strip()
                mac = row[2].strip()
                win = row[3].strip()
            elif len(row) >= 3:
                action = row[0].strip()
                mac = row[1].strip()
                win = row[2].strip()
            else:
                continue
            if not action:
                continue
            items.append({
                "action": action,
                "shortcut": mac or win,
                "shortcutWin": win if win and win != mac else None,
                "category": cur_cat,
            })
    return items


def parse_notion():
    items = []
    csv_path = os.path.join(
        EXPORT_BASE,
        "NOTION/Sem título/ATALHOS/[CCN] Atalhos do Notion (1) 3548112a633280fbb539cb93667e7532.csv",
    )
    with open(csv_path, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for r in reader:
            name = (r.get("Nome") or "").strip()
            shortcut = (r.get("Atalho") or "").strip()
            desc = (r.get("Descrição") or "").strip()
            fav = (r.get("Favoritar") or "").strip().lower() == "yes"
            tipo = (r.get("Tipo") or "Geral").strip() or "Geral"
            if not name:
                continue
            items.append({
                "action": name,
                "shortcut": shortcut,
                "description": desc,
                "category": tipo,
                "favorite": fav,
            })

    # Also include Notion Formulas
    for _, table in parse_html_tables("NOTION/Sem título/FÓRMULAS 3548112a633280c5ae29f0a1fb2ac7ce.html"):
        if not table or len(table) < 2:
            continue
        for row in table[1:]:
            name = row[0].strip() if len(row) > 0 else ""
            desc = row[1].strip() if len(row) > 1 else ""
            ex = row[2].strip() if len(row) > 2 else ""
            if not name:
                continue
            items.append({
                "action": name,
                "shortcut": ex or name,
                "description": desc,
                "category": "Fórmulas",
            })
    return items


def parse_bangs():
    json_path = os.path.join(EXPORT_BASE, "!BANGS/custombangs.json")
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
    items = []
    for b in data.get("bangs", []):
        kw = b.get("keyword", "")
        alias = b.get("alias")
        default_url = b.get("defaultUrl", "")
        urls = b.get("urls", [])
        shortcut = f"!{kw}" + (f" (alias: !{alias})" if alias else "")
        items.append({
            "action": default_url.replace("https://", "").replace("http://", "").rstrip("/"),
            "shortcut": shortcut,
            "description": urls[0] if urls else default_url,
            "url": default_url,
            "category": "Custom Bangs",
        })
    return items


def vscode_shortcuts():
    # Extracted directly from VSCODE/VSCODE_KEYBOARD_SHORTCUTS.pdf
    raw = [
        ("General", [
            ("Show Command Palette", "⇧⌘P, F1"),
            ("Quick Open, Go to File…", "⌘P"),
            ("New window/instance", "⇧⌘N"),
            ("Close window/instance", "⌘W"),
            ("User Settings", "⌘,"),
            ("Keyboard Shortcuts", "⌘K ⌘S"),
        ]),
        ("Basic editing", [
            ("Cut line (empty selection)", "⌘X"),
            ("Copy line (empty selection)", "⌘C"),
            ("Move line down/up", "⌥↓ / ⌥↑"),
            ("Copy line down/up", "⇧⌥↓ / ⇧⌥↑"),
            ("Delete line", "⇧⌘K"),
            ("Insert line below/above", "⌘Enter / ⇧⌘Enter"),
            ("Jump to matching bracket", "⇧⌘\\"),
            ("Indent/outdent line", "⌘] / ⌘["),
            ("Go to beginning/end of line", "Home / End"),
            ("Go to beginning/end of file", "⌘↑ / ⌘↓"),
            ("Scroll line up/down", "⌃PgUp / ⌃PgDn"),
            ("Scroll page up/down", "⌘PgUp / ⌘PgDn"),
            ("Fold/unfold region", "⌥⌘[ / ⌥⌘]"),
            ("Fold/unfold all subregions", "⌘K ⌘[ / ⌘K ⌘]"),
            ("Fold/unfold all regions", "⌘K ⌘0 / ⌘K ⌘J"),
            ("Add line comment", "⌘K ⌘C"),
            ("Remove line comment", "⌘K ⌘U"),
            ("Toggle line comment", "⌘/"),
            ("Toggle block comment", "⇧⌥A"),
            ("Toggle word wrap", "⌥Z"),
        ]),
        ("Multi-cursor and selection", [
            ("Insert cursor", "⌥ + click"),
            ("Insert cursor above", "⌥⌘↑"),
            ("Insert cursor below", "⌥⌘↓"),
            ("Undo last cursor operation", "⌘U"),
            ("Insert cursor at end of each line selected", "⇧⌥I"),
            ("Select current line", "⌘L"),
            ("Select all occurrences of current selection", "⇧⌘L"),
            ("Select all occurrences of current word", "⌘F2"),
            ("Expand / shrink selection", "⌃⇧⌘→ / ←"),
            ("Column (box) selection", "⇧⌥ + drag mouse"),
            ("Column (box) selection up/down", "⇧⌥⌘↑ / ↓"),
            ("Column (box) selection left/right", "⇧⌥⌘← / →"),
            ("Column (box) selection page up", "⇧⌥⌘PgUp"),
            ("Column (box) selection page down", "⇧⌥⌘PgDn"),
        ]),
        ("Search and replace", [
            ("Find", "⌘F"),
            ("Replace", "⌥⌘F"),
            ("Find next/previous", "⌘G / ⇧⌘G"),
            ("Select all occurrences of Find match", "⌥Enter"),
            ("Add selection to next Find match", "⌘D"),
            ("Move last selection to next Find match", "⌘K ⌘D"),
        ]),
        ("Rich languages editing", [
            ("Trigger suggestion", "⌃Space, ⌘I"),
            ("Trigger parameter hints", "⇧⌘Space"),
            ("Format document", "⇧⌥F"),
            ("Format selection", "⌘K ⌘F"),
            ("Go to Definition", "F12"),
            ("Peek Definition", "⌥F12"),
            ("Open Definition to the side", "⌘K F12"),
            ("Quick Fix", "⌘."),
            ("Show References", "⇧F12"),
            ("Rename Symbol", "F2"),
            ("Trim trailing whitespace", "⌘K ⌘X"),
            ("Change file language", "⌘K M"),
        ]),
        ("Navigation", [
            ("Show all Symbols", "⌘T"),
            ("Go to Line...", "⌃G"),
            ("Go to File...", "⌘P"),
            ("Go to Symbol...", "⇧⌘O"),
            ("Show Problems panel", "⇧⌘M"),
            ("Go to next/previous error or warning", "F8 / ⇧F8"),
            ("Navigate editor group history", "⌃⇧Tab"),
            ("Go back/forward", "⌃- / ⌃⇧-"),
            ("Toggle Tab moves focus", "⌃⇧M"),
        ]),
        ("Editor management", [
            ("Close editor", "⌘W"),
            ("Close folder", "⌘K F"),
            ("Split editor", "⌘\\"),
            ("Focus into 1st, 2nd, 3rd editor group", "⌘1 / ⌘2 / ⌘3"),
            ("Focus into previous/next editor group", "⌘K ⌘← / ⌘K ⌘→"),
            ("Move editor left/right", "⌘K ⇧⌘← / ⌘K ⇧⌘→"),
            ("Move active editor group", "⌘K ← / ⌘K →"),
        ]),
        ("File management", [
            ("New File", "⌘N"),
            ("Open File...", "⌘O"),
            ("Save", "⌘S"),
            ("Save As...", "⇧⌘S"),
            ("Save All", "⌥⌘S"),
            ("Close", "⌘W"),
            ("Close All", "⌘K ⌘W"),
            ("Reopen closed editor", "⇧⌘T"),
            ("Keep preview mode editor open", "⌘K Enter"),
            ("Open next / previous", "⌃Tab / ⌃⇧Tab"),
            ("Copy path of active file", "⌘K P"),
            ("Reveal active file in Finder", "⌘K R"),
            ("Show active file in new window/instance", "⌘K O"),
        ]),
        ("Display", [
            ("Toggle full screen", "⌃⌘F"),
            ("Toggle editor layout (horizontal/vertical)", "⌥⌘0"),
            ("Zoom in/out", "⌘= / ⇧⌘-"),
            ("Toggle Sidebar visibility", "⌘B"),
            ("Show Explorer / Toggle focus", "⇧⌘E"),
            ("Show Search", "⇧⌘F"),
            ("Show Source Control", "⌃⇧G"),
            ("Show Debug", "⇧⌘D"),
            ("Show Extensions", "⇧⌘X"),
            ("Replace in files", "⇧⌘H"),
            ("Toggle Search details", "⇧⌘J"),
            ("Show Output panel", "⇧⌘U"),
            ("Open Markdown preview", "⇧⌘V"),
            ("Open Markdown preview to the side", "⌘K V"),
            ("Zen Mode (Esc Esc to exit)", "⌘K Z"),
        ]),
        ("Debug", [
            ("Toggle breakpoint", "F9"),
            ("Start/Continue", "F5"),
            ("Step into/ out", "F11 / ⇧F11"),
            ("Step over", "F10"),
            ("Stop", "⇧F5"),
            ("Show hover", "⌘K ⌘I"),
        ]),
        ("Integrated terminal", [
            ("Show integrated terminal", "⌃`"),
            ("Create new terminal", "⌃⇧`"),
            ("Copy selection", "⌘C"),
            ("Scroll up/down", "⌘↑ / ↓"),
            ("Scroll page up/down", "PgUp / PgDn"),
            ("Scroll to top/bottom", "⌘Home / End"),
        ]),
    ]
    items = []
    for cat, rows in raw:
        for action, shortcut in rows:
            items.append({"action": action, "shortcut": shortcut, "category": cat})
    return items


def _format_thor_shortcut(raw_shortcut: str) -> str:
    """Convert Thor shortcut notation (e.g. 'ctrl+alt+t') to Hub display format."""
    mod_map = {
        "alt": "Option",
        "opt": "Option",
        "option": "Option",
        "ctrl": "Control",
        "control": "Control",
        "shift": "Shift",
        "cmd": "Command",
        "command": "Command",
    }
    mod_order = {"Option": 0, "Control": 1, "Shift": 2, "Command": 3}
    parts = [p.strip() for p in raw_shortcut.split("+") if p.strip()]
    mods = []
    keys = []
    for p in parts:
        low = p.lower()
        if low in mod_map:
            mods.append(mod_map[low])
        else:
            keys.append(p.upper() if len(p) == 1 and p.isalpha() else p)
    mods.sort(key=lambda m: mod_order.get(m, 99))
    return " + ".join(mods + keys)


def _load_thor_shortcuts():
    """Load live Thor.app shortcuts from apps.json with up-to-date fallback."""
    thor_descriptions = {
        "Replace Monitor": "Thor: Replace Monitor (Tela externa principal)",
        "Secondary Monitor": "Thor: Secondary Monitor (MacBook + externo)",
        "Clamshell Monitor": "Thor: Clamshell Monitor (Modo tampa fechada)",
    }
    apps_json = os.path.expanduser("~/Library/Application Support/Thor/apps.json")
    if os.path.exists(apps_json):
        try:
            with open(apps_json, "r", encoding="utf-8") as f:
                entries = json.load(f)
            items = []
            for entry in entries:
                name = entry.get("appDisplayName", "").strip()
                raw_sc = entry.get("shortcut", "").strip()
                if not name or not raw_sc:
                    continue
                action = thor_descriptions.get(name, f"Thor: {name}")
                items.append({
                    "action": action,
                    "shortcut": _format_thor_shortcut(raw_sc),
                    "category": "THOR — ALTERNADOR DE APPS",
                })
            if items:
                return items
        except Exception:
            pass

    return [
        {"action": "Thor: Replace Monitor (Tela externa principal)", "shortcut": "Option + 1", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Secondary Monitor (MacBook + externo)", "shortcut": "Option + 2", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Clamshell Monitor (Modo tampa fechada)", "shortcut": "Option + 3", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Antigravity", "shortcut": "Option + A", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Discord", "shortcut": "Option + D", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: WhatsApp", "shortcut": "Option + W", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: AyuGram", "shortcut": "Option + T", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Ferdium", "shortcut": "Option + F", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: System Settings", "shortcut": "Option + ,", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Antigravity Tools", "shortcut": "Option + Control + T", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Bitwarden", "shortcut": "Option + B", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: M.C.P PERSONAL OS", "shortcut": "Option + P", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: Feishin", "shortcut": "Option + Shift + F", "category": "THOR — ALTERNADOR DE APPS"},
        {"action": "Thor: SimpleLogin", "shortcut": "Option + S", "category": "THOR — ALTERNADOR DE APPS"},
    ]


def macos_special_shortcuts():
    """Thor & custom macOS/peripheral shortcuts from system-improvements."""
    return _load_thor_shortcuts() + [
        # Especiais macOS & Periféricos (system-improvements)
        {"action": "Copyboard (CopyClip Sync — Histórico)", "shortcut": "Option + C", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Central de Notificações / Widgets", "shortcut": "Option + N", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Abrir Launchpad (Zero-TCC)", "shortcut": "Home", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Abrir Launchpad (Toque isolado <400ms)", "shortcut": "Left Command", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Atuar como Right Command (⌘)", "shortcut": "AltGr", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Diminuir Brilho", "shortcut": "F1", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Aumentar Brilho", "shortcut": "F2", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Mission Control", "shortcut": "F3", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Spotlight / Busca", "shortcut": "F4", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Ditado / Microfone", "shortcut": "F5", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Não Perturbe / Foco", "shortcut": "F6", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Faixa Anterior / Rewind", "shortcut": "F7", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Play / Pause", "shortcut": "F8", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Próxima Faixa / Fast Forward", "shortcut": "F9", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Mudo", "shortcut": "F10", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Diminuir Volume", "shortcut": "F11", "category": "ESPECIAIS & PERIFÉRICOS"},
        {"action": "Aumentar Volume", "shortcut": "F12", "category": "ESPECIAIS & PERIFÉRICOS"},
    ]


def main():
    platforms = [
        {
            "id": "macos",
            "name": "Apple macOS",
            "group": "Sistema",
            "icon": "laptop",
            "color": "#a855f7",
            "items": (
                macos_special_shortcuts()
                + parse_simple_platform("APPLE MAC OS 3548112a63328061a337ed7ed3fc65ba.html", "Geral")
            ),
        },
        {
            "id": "finder",
            "name": "Finder",
            "group": "Sistema",
            "icon": "folder",
            "color": "#3b82f6",
            "items": parse_simple_platform("FINDER 3548112a6332802498d0ebe057032dcd.html", "Finder & Sistema"),
        },
        {
            "id": "spotlight",
            "name": "Spotlight",
            "group": "Sistema",
            "icon": "search",
            "color": "#06b6d4",
            "items": parse_simple_platform("SPOTLIGTH 3548112a63328012b8d1eb8aa6173567.html", "Busca Rápida"),
        },
        {
            "id": "terminal",
            "name": "Terminal",
            "group": "Dev & CLI",
            "icon": "terminal",
            "color": "#22c55e",
            "items": parse_simple_platform("TERMINAL 3548112a6332802ca4eef0c82042b593.html", "Geral"),
        },
        {
            "id": "disk-utility",
            "name": "Disk Utility",
            "group": "Sistema",
            "icon": "hard-drive",
            "color": "#64748b",
            "items": parse_simple_platform("DISK UTILITY 3548112a6332805899b1cb40c94fb2d4.html", "Discos & Imagens"),
        },
        {
            "id": "vscode",
            "name": "VS Code",
            "group": "Dev & CLI",
            "icon": "code",
            "color": "#007acc",
            "items": vscode_shortcuts(),
        },
        {
            "id": "brave",
            "name": "Brave",
            "group": "Navegador & Web",
            "icon": "globe",
            "color": "#f97316",
            "items": parse_simple_platform("BRAVE 3548112a633280f982e1cd12ff401b8e.html", "Navegação"),
        },
        {
            "id": "bangs",
            "name": "!Bangs",
            "group": "Navegador & Web",
            "icon": "zap",
            "color": "#eab308",
            "items": parse_bangs(),
        },
        {
            "id": "google-drive",
            "name": "Google Drive",
            "group": "Produtividade",
            "icon": "cloud",
            "color": "#10b981",
            "items": parse_simple_platform("GOOGLE DRIVE 3548112a6332803791d1ea901e69a134.html", "Geral"),
        },
        {
            "id": "google-photos",
            "name": "Google Photos",
            "group": "Produtividade",
            "icon": "image",
            "color": "#ec4899",
            "items": parse_simple_platform("GOOGLE PHOTOS 3548112a633280e1acc0cfb4a644f76c.html", "Geral"),
        },
        {
            "id": "notion",
            "name": "Notion",
            "group": "Produtividade",
            "icon": "file-text",
            "color": "#e2e8f0",
            "items": parse_notion(),
        },
        {
            "id": "telegram",
            "name": "Telegram",
            "group": "Comunicação",
            "icon": "send",
            "color": "#38bdf8",
            "items": parse_telegram("TELEGRAM 3548112a633280a197bee7650f82a439.html"),
        },
    ]

    total = sum(len(p["items"]) for p in platforms)
    payload = {
        "generatedAt": "2026-12-01",
        "totalShortcuts": total,
        "platforms": platforms,
    }

    with open(os.path.join(OUT_DIR, "data.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    with open(os.path.join(OUT_DIR, "data.js"), "w", encoding="utf-8") as f:
        f.write("window.SHORTCUTS_DATA = ")
        json.dump(payload, f, ensure_ascii=False)
        f.write(";\n")

    print(f"Extracted {total} items across {len(platforms)} platforms:")
    for p in platforms:
        cats = len(set(i["category"] for i in p["items"]))
        print(f"  - {p['name']:15s}: {len(p['items']):3d} items ({cats} categories)")


if __name__ == "__main__":
    main()
