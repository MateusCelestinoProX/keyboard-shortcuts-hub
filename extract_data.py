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
        {"action": "Thor: Helium", "shortcut": "Option + H", "category": "THOR — ALTERNADOR DE APPS"},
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


def antigravity_shortcuts():
    """Complete official Google Antigravity 2.0 shortcuts (App, IDE & CLI)."""
    return [
        # 1. Antigravity App — Navegação & Paletas
        {"action": "Abrir Paleta de Conversas (Conversations)", "shortcut": "Cmd + K", "shortcutWin": "Ctrl + K", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Buscar Arquivos no Projeto (Files)", "shortcut": "Cmd + P", "shortcutWin": "Ctrl + P", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Trocar de Projeto (Projects)", "shortcut": "Cmd + Shift + K", "shortcutWin": "Ctrl + Shift + K", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Paleta de Comandos (Commands)", "shortcut": "Cmd + Shift + P", "shortcutWin": "Ctrl + Shift + P", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Buscar Texto (Conversa, Arquivo, HTML, Browser, Settings)", "shortcut": "Cmd + F", "shortcutWin": "Ctrl + F", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Ir para Próxima / Anterior Ocorrência na Busca", "shortcut": "Enter / Shift + Enter", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Focar Caixa de Mensagem (Composer)", "shortcut": "Cmd + L", "shortcutWin": "Ctrl + L", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Nova Conversa (ou alternar Projeto ↔ Standalone na Home)", "shortcut": "Cmd + N", "shortcutWin": "Ctrl + N", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Conversa Anterior / Próxima na Barra Lateral", "shortcut": "Option + ↑ / Option + ↓", "shortcutWin": "Alt + ↑ / Alt + ↓", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Mover Conversa na Barra Lateral (inclui Fixadas)", "shortcut": "Option + Shift + ↑ / Option + Shift + ↓", "shortcutWin": "Alt + Shift + ↑ / Alt + Shift + ↓", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Fixar / Desafixar Conversa Ativa (Pin)", "shortcut": "Option + Cmd + P", "shortcutWin": "Alt + Shift + P", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Arquivar Conversa Atual", "shortcut": "Cmd + Option + A", "shortcutWin": "Ctrl + Alt + A", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Rolar Conversa (Página / Início / Fim)", "shortcut": "Page Up / Page Down / Home / End", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Abrir Configurações (Settings)", "shortcut": "Cmd + ,", "shortcutWin": "Ctrl + ,", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Abrir Editor de Atalhos (Settings > Shortcuts)", "shortcut": "Option + Cmd + /", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Abrir Nova Janela do App", "shortcut": "Cmd + Shift + N", "shortcutWin": "Ctrl + Shift + N", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Aumentar / Diminuir / Resetar Zoom da Janela", "shortcut": "Cmd + = / Cmd + - / Cmd + 0", "shortcutWin": "Ctrl + = / Ctrl + - / Ctrl + 0", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Alternar Developer Tools", "shortcut": "Option + Cmd + I", "shortcutWin": "Ctrl + Shift + I", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Selecionar Tudo no Painel ou Terminal Focado", "shortcut": "Cmd + A", "shortcutWin": "Ctrl + A", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},
        {"action": "Fechar Diálogo, Menu ou Sair da Caixa de Mensagem", "shortcut": "Esc", "category": "ANTIGRAVITY APP — NAVEGAÇÃO & PALETAS"},

        # 2. Antigravity App — Painel Lateral, Overview, Terminal & Browser
        {"action": "Mostrar / Ocultar Painel Overview", "shortcut": "Cmd + Option + O", "shortcutWin": "Ctrl + Alt + O", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Mostrar / Ocultar Painel Lateral (Side Panel)", "shortcut": "Cmd + Shift + B", "shortcutWin": "Ctrl + Shift + B", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Maximizar / Restaurar Painel Lateral", "shortcut": "Cmd + Shift + M", "shortcutWin": "Ctrl + Shift + M", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Abrir Nova Aba no Painel Lateral (ou Browser)", "shortcut": "Cmd + T", "shortcutWin": "Ctrl + T", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Fechar Aba Atual (ou Janela sem abas)", "shortcut": "Cmd + W", "shortcutWin": "Ctrl + W", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Reabrir Última Aba Fechada (na mesma posição)", "shortcut": "Cmd + Shift + T", "shortcutWin": "Ctrl + Shift + T", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Próxima / Anterior Aba no Painel Lateral", "shortcut": "Ctrl + Tab / Ctrl + Shift + Tab", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Dividir Conversa à Direita (Split Right)", "shortcut": "Cmd + D", "shortcutWin": "Ctrl + D", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Dividir Conversa Abaixo (Split Down)", "shortcut": "Cmd + Shift + D", "shortcutWin": "Ctrl + Shift + D", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Mostrar / Ocultar Terminal Integrado (Sidebar)", "shortcut": "Cmd + J / Cmd + `", "shortcutWin": "Ctrl + J / Ctrl + `", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Dividir Terminal Lado a Lado (Split Terminal)", "shortcut": "Cmd + \\", "shortcutWin": "Ctrl + Shift + 5", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Iniciar Side Question a partir da Seleção no Terminal", "shortcut": "Cmd + E", "shortcutWin": "Ctrl + E", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Abrir Link no Built-in Browser em Aba de Fundo", "shortcut": "Cmd + Click", "shortcutWin": "Ctrl + Click", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Abrir Link no Built-in Browser em Nova Aba Ativa", "shortcut": "Cmd + Shift + Click", "shortcutWin": "Ctrl + Shift + Click", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},
        {"action": "Abrir Link no Navegador Externo Padrão", "shortcut": "Shift + Click", "category": "ANTIGRAVITY APP — PAINEL LATERAL & SPLIT VIEW"},

        # 3. Antigravity App — Composer, Citações, Review & Voz
        {"action": "Enviar Mensagem ou Confirmar Commit no Painel Review", "shortcut": "Enter", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Enviar Mensagem (modo opcional em Settings > Input Box)", "shortcut": "Cmd + Enter", "shortcutWin": "Ctrl + Enter", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Inserir Quebra de Linha no Composer / Commit", "shortcut": "Shift + Enter", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Colar Texto Simples (sem formatação) no Composer", "shortcut": "Cmd + Shift + V", "shortcutWin": "Ctrl + Shift + V", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Mencionar Arquivos, Pastas, Regras ou Conversas", "shortcut": "@", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Abrir Menu de Slash Commands / Workflows no Composer", "shortcut": "/", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Navegar e Selecionar Sugestão @ ou /", "shortcut": "↑ / ↓ / Tab / Enter", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Citar Seleção para o Composer (Chat, Arquivo, Diff, PDF, Web)", "shortcut": "Cmd + L / Cmd + I", "shortcutWin": "Ctrl + L / Ctrl + I", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Comentar Seleção em Página Web ou PDF no Painel Lateral", "shortcut": "C", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Cancelar Pergunta Interativa do Agente (Question Prompt)", "shortcut": "Ctrl + C", "shortcutWin": "Ctrl + D", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Iniciar / Parar Ditado por Voz no Composer ou Comentário", "shortcut": "Ctrl + M", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Silenciar / Ativar Microfone no Voice Mode (Live)", "shortcut": "Option + M", "shortcutWin": "Alt + M", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Silenciar / Ativar Voz do Agente no Voice Mode (Live)", "shortcut": "Shift + Option + M", "shortcutWin": "Alt + Shift + M", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Ouvir Voz Anterior / Próxima no Diálogo de Voz", "shortcut": "← / →", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Mover Dock Flutuante de Voz (com orb focado via Tab)", "shortcut": "Option + ↑ / Option + ↓ / Option + ← / Option + →", "shortcutWin": "Alt + ↑ / Alt + ↓ / Alt + ← / Alt + →", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},
        {"action": "Criar Projeto Remoto (Remote Agents)", "shortcut": "Ctrl + S", "category": "ANTIGRAVITY APP — COMPOSER, CITAÇÕES & VOZ"},

        # 4. Antigravity IDE & Extensões (VS Code, Visual Studio, Eclipse)
        {"action": "Alternar Editor ↔ Agent Manager (Antigravity IDE)", "shortcut": "Cmd + E", "shortcutWin": "Ctrl + E", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Focar Painel do Agente / Enviar Seleção do Editor", "shortcut": "Cmd + L", "shortcutWin": "Ctrl + L", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Abrir Painel do Agente (Alternativo)", "shortcut": "Cmd + Shift + I", "shortcutWin": "Ctrl + Shift + I", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Enviar Seleção ou Output do Terminal para o Chat", "shortcut": "Cmd + L", "shortcutWin": "Ctrl + Alt + L", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Comando AI Inline no Editor ou Terminal", "shortcut": "Cmd + I", "shortcutWin": "Ctrl + I", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Iniciar Nova Conversa no Painel do Agente (IDE)", "shortcut": "Cmd + Shift + L", "shortcutWin": "Ctrl + Shift + L", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Aceitar Supercomplete / Tab-to-Jump / Tab-to-Import", "shortcut": "Tab", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Dispensar Supercomplete / Interromper Agente (Painel Focado)", "shortcut": "Esc", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Aceitar Alteração Inline Focada / Diff / Step do Agente", "shortcut": "Option + Enter", "shortcutWin": "Alt + Enter", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Rejeitar Alteração Inline Focada / Diff / Step do Agente", "shortcut": "Option + Shift + Enter", "shortcutWin": "Alt + Shift + Enter", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Desfazer Decisão de Diff Inline (Accept/Reject)", "shortcut": "Cmd + Z", "shortcutWin": "Ctrl + Z", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Refazer Decisão de Diff Inline (Accept/Reject)", "shortcut": "Cmd + Shift + Z", "shortcutWin": "Ctrl + Y", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Adicionar Comentário Inline no Código para o Agente", "shortcut": "Cmd + Option + M", "shortcutWin": "Ctrl + Alt + M", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Ir para Prompt Anterior / Próximo na Conversa (IDE)", "shortcut": "Cmd + Option + [ / Cmd + Option + ]", "shortcutWin": "Ctrl + Alt + [ / Ctrl + Alt + ]", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Visual Studio: Toggle Janela Antigravity (+ Seleção)", "shortcut": "Ctrl + \\, Ctrl + Alt + L", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Visual Studio: Enviar Seleção do Output para o Chat", "shortcut": "Ctrl + \\, Ctrl + Alt + T", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Visual Studio: Nova Conversa", "shortcut": "Ctrl + \\, Ctrl + Shift + L", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Visual Studio: Aprovar / Rejeitar Step do Agente", "shortcut": "Ctrl + \\, Alt + Enter / Ctrl + \\, Shift + Alt + Enter", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Visual Studio: Interromper Agente em Execução", "shortcut": "Ctrl + \\, Esc", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Eclipse: Abrir / Ocultar View de Chat Antigravity", "shortcut": "Cmd + Option + E", "shortcutWin": "Ctrl + Alt + K", "category": "ANTIGRAVITY IDE & EXTENSÕES"},
        {"action": "Eclipse: Retornar Foco do Chat ao Editor Ativo", "shortcut": "Esc / F12", "category": "ANTIGRAVITY IDE & EXTENSÕES"},

        # 5. Antigravity CLI (agy) — Controles Globais, Prompt & Voz
        {"action": "Enviar Prompt / Confirmar Seleção (cli.enter)", "shortcut": "Enter", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Inserir Quebra de Linha no Prompt (prompt.insert_newline)", "shortcut": "Shift + Enter / Ctrl + J / Option + Enter", "shortcutWin": "Shift + Enter / Ctrl + J / Alt + Enter", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Quebra de Linha Universal com Barra Invertida", "shortcut": "\\, Enter", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Alternar Envio Imediato vs Fila (prompt.submit_alternate)", "shortcut": "Option + M", "shortcutWin": "Alt + M", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Interromper Turno Atual ou Sair (2× ocioso)", "shortcut": "Ctrl + C", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Fechar Painel, Parar Stream ou Limpar Prompt (2×)", "shortcut": "Esc", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Sair do CLI (prompt vazio) ou Apagar à Frente", "shortcut": "Ctrl + D", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Suspender Sessão CLI para Segundo Plano", "shortcut": "Ctrl + Z", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Limpar e Redesenhar Tela do Terminal (cli.clear_screen)", "shortcut": "Ctrl + L", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Ciclar Modo (default → accept-edits → auto → plan)", "shortcut": "Shift + Tab", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Expandir / Recolher Detalhes de Ferramentas (view.toggle_trajectory)", "shortcut": "Ctrl + O", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Abrir Painel de Revisão de Artifacts (view.review_artifact)", "shortcut": "Ctrl + R", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Abrir Prompt no Editor Externo $EDITOR (edit.open_editor)", "shortcut": "Ctrl + G", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Colar Imagem, Vídeo ou Texto do Clipboard (edit.paste)", "shortcut": "Ctrl + V", "shortcutWin": "Ctrl + V / Alt + V", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Mover Cursor para Início / Fim da Linha no Prompt", "shortcut": "Ctrl + A / Ctrl + E", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Avançar / Voltar Uma Palavra (para em pontuação)", "shortcut": "Option + F / Option + B", "shortcutWin": "Alt + F / Alt + B", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Apagar Palavra Anterior / Próxima no Prompt", "shortcut": "Ctrl + W / Option + D", "shortcutWin": "Ctrl + W / Alt + D", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Desfazer / Refazer Edição no Prompt", "shortcut": "Ctrl + _ / Ctrl + Shift + Z", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Copiar (Yank) Texto Selecionado no Prompt", "shortcut": "Ctrl + Y", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Slash Commands (/), Shell Direto (!), Arquivos (@), Ajuda (?)", "shortcut": "/ / ! / @ / ?", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Aceitar Sugestão de Slash Command ou Caminho", "shortcut": "Tab", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Iniciar / Parar Ditado por Voz (voice.start_dictation)", "shortcut": "F5", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Iniciar Voice Mode Live ou Silenciar Microfone", "shortcut": "F6", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Silenciar / Ativar Microfone no Voice Mode CLI", "shortcut": "Shift + F6", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Encerrar Voice Mode Live no CLI", "shortcut": "F7", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},
        {"action": "Abrir Tarefas em Segundo Plano (/tasks)", "shortcut": "Ctrl + T", "category": "ANTIGRAVITY CLI (agy) — GLOBAL & PROMPT"},

        # 6. Antigravity CLI (agy) — Subagents, Swarm & Aprovações
        {"action": "Saltar para Próximo Subagent Aguardando (subagent.jump_to_waiting)", "shortcut": "Option + J", "shortcutWin": "Alt + J", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Aprovar Ação Pendente de Subagent no Alerta (subagent.approve_fast)", "shortcut": "Ctrl + K", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Abrir Live Swarm Board em Tela Cheia (swarm.board)", "shortcut": "Option + S", "shortcutWin": "Alt + S", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Dispensar Status de Swarm Finalizado (swarm.dismiss)", "shortcut": "Option + X", "shortcutWin": "Alt + X", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Aprovar / Rejeitar Ferramenta, Comando ou Artifact Proposto", "shortcut": "Y / N", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Abrir Edição / Arquivo Novo como Diff em Tela Cheia", "shortcut": "F", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Editar Comando e Permissões em Tela Cheia Antes de Aprovar", "shortcut": "Ctrl + G", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Painel /agents: Encerrar Subagent em Execução (CancelSubagent)", "shortcut": "K", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Painel /agents: Aprovar / Negar Solicitação Inline", "shortcut": "A / D", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Swarm Board: Alternar entre Roster, Posts e Message", "shortcut": "Tab / Shift + Tab", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Swarm Board: Expandir Post (Space) ou Mostrar Message (Enter)", "shortcut": "Space / Enter", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Swarm Board: Post Anterior / Próximo no Painel Message", "shortcut": "[ / ]", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},
        {"action": "Swarm Board: Follow (f), Filtrar (p), Zoom (z), Abrir (o), Sair (q)", "shortcut": "F / P / Z / O / Q", "category": "ANTIGRAVITY CLI (agy) — SUBAGENTS, SWARM & APROVAÇÕES"},

        # 7. Antigravity CLI (agy) — Artifacts, /diff, /codesearch, /resume & Painéis
        {"action": "Artifact Picker: Aprovar Todos / Rejeitar Todos os Arquivos", "shortcut": "Shift + A / Shift + R", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Artifact Picker: Preview Inline 12 Linhas (p) & Botões (h/l)", "shortcut": "P / H / L", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Artifact Viewer: Rolar (j/k) e Saltar para Topo / Fim (g / Shift+G)", "shortcut": "J / K / G / Shift + G", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Artifact Viewer: Meia Página Abaixo / Acima", "shortcut": "Ctrl + D / Ctrl + U", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Artifact Viewer: Comentar Linha (c), Apagar (d), Linhas (l)", "shortcut": "C / D / L", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Artifact Viewer: Alternar Mermaid (m) & Zoom Kitty", "shortcut": "M / Ctrl + = / Ctrl + -", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/diff: Alternar All Changes / Per Turn / Commit Tree", "shortcut": "← / → / Tab / Shift + Tab", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/diff: Próximo / Anterior Bloco de Mudança entre Arquivos", "shortcut": "N / Shift + N", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/diff: Turno Anterior / Próximo ([ / ]) & Buscar no Diff (/)", "shortcut": "[ / ] / /", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/diff: Alternar Somente Mudanças ↔ Arquivo Todo (f) & Dobrar", "shortcut": "F / Ctrl + O", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/diff & /codesearch: Comentar Linha (c) & Apagar Comentário (d)", "shortcut": "C / D", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/codesearch: Abrir no Visualizador (Enter) ou Editor Externo", "shortcut": "Enter / Ctrl + G", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/resume: Alternar Lista ↔ Agrupado (Ctrl+F) & Expandir Grupo", "shortcut": "Ctrl + F / Ctrl + E", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/resume: Renomear Conversa (F2) & Excluir Conversa (F4)", "shortcut": "F2 / F4", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/permissions: Adicionar Regra (a), Editar (e / Ctrl+G), Apagar (d)", "shortcut": "A / E / D", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/plugin: Alternar Abas (Tab), Instalar/Remover (Ctrl+S), Ativar", "shortcut": "Tab / Ctrl + S / Space", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "/plugin Discover: Expandir Shelf (Ctrl+E) & Saltar Shelf ([ / ])", "shortcut": "Ctrl + E / [ / ]", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Card /btw: Expandir (Tab), Ciclar Respostas (←/→), Dispensar (Esc)", "shortcut": "Tab / ← / → / Esc", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Scroll Geral em Painéis: Página (PgUp/PgDn), Meia Página, Topo/Fim", "shortcut": "PgUp / PgDn / Shift + ↑ / Shift + ↓", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},
        {"action": "Ir ao Topo / Fim da Visualização TUI", "shortcut": "Ctrl + Home / Ctrl + End", "category": "ANTIGRAVITY CLI (agy) — ARTIFACTS, /diff & PAINÉIS"},

        # 8. Antigravity CLI (agy) — Vim Editor Mode
        {"action": "Vim: Entrar em Modo NORMAL (a partir de INSERT / VISUAL)", "shortcut": "Esc / Ctrl + C", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Entrar em INSERT (i/I início, a/A fim, o/O nova linha)", "shortcut": "I / A / O", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Seleção VISUAL por Caractere (v) ou por Linha (V)", "shortcut": "V / Shift + V", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Enviar Prompt em Qualquer Modo (ou ZZ no NORMAL)", "shortcut": "Ctrl + S / Ctrl + Enter / Z, Z", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Inserir Quebra de Linha no Modo INSERT", "shortcut": "Shift + Enter / Ctrl + J", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Mover Cursor (h/j/k/l), Palavras (w/b/e), Extremos (gg/G)", "shortcut": "H / J / K / L / G", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Operadores Delete (d), Change (c), Yank (y) + Text Objects", "shortcut": "D / C / Y", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Apagar Char (x), Colar (p/P), Desfazer/Refazer (u/U)", "shortcut": "X / P / U", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Executar Slash Command (/) ou Shell (!) do Modo NORMAL", "shortcut": "/ / !", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},
        {"action": "Vim: Abrir Cheat Sheet de Atalhos (no prompt vazio em NORMAL)", "shortcut": "?", "category": "ANTIGRAVITY CLI (agy) — VIM EDITOR MODE"},

        # 9. Slash Commands Oficiais (App & CLI)
        {"action": "Planejar arquitetura antes de editar arquivos", "shortcut": "/plan", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Entrevista guiada para alinhar requisitos antes de executar", "shortcut": "/grill-me", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Execução autônoma contínua até verificar meta concluída", "shortcut": "/goal", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Raciocínio profundo multi-agente sob demanda (planos pagos)", "shortcut": "/boost", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Orquestrar enxame de workers em quadro compartilhado", "shortcut": "/swarm / /swarm board", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Equipes colaborativas para projetos de longo horizonte", "shortcut": "/teamwork", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Orquestrar subagents paralelos via script Python", "shortcut": "/run-workflow", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Delegar navegação web e testes visuais ao browser subagent", "shortcut": "/browser", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Fazer pergunta paralela sem poluir o contexto principal", "shortcut": "/btw", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Compactar conversa em checkpoint de contexto", "shortcut": "/compact", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Bifurcar (/fork) ou reverter conversa (/rewind)", "shortcut": "/fork / /rewind", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Retomar sessão (/resume) ou iniciar nova (/clear)", "shortcut": "/resume / /clear", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Abrir Diff (/diff), Code Search (/codesearch) e Artifacts", "shortcut": "/diff / /cs / /artifact", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Monitorar Agentes (/agents), Tarefas (/tasks) e Contexto", "shortcut": "/agents / /tasks / /context", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Configurações (/config), Atalhos (/keybindings) e Permissões", "shortcut": "/config / /keybindings / /permissions", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Gerenciar MCP (/mcp), Plugins (/plugin), Skills e Hooks", "shortcut": "/mcp / /plugin / /skills / /hooks", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Escolher Modelo (/model), Esforço (/effort) e Ver Cota (/usage)", "shortcut": "/model / /effort / /usage", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Voice Live (/voice live), Ditado (/record) e Remote Control", "shortcut": "/voice / /record / /remote-control", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Capturar correções em regras/skills (/learn) e Agendar (/schedule)", "shortcut": "/learn / /schedule", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
        {"action": "Consultar Docs Oficiais (/antigravity-guide) e Customizações", "shortcut": "/antigravity-guide / /agy-customizations", "category": "SLASH COMMANDS OFICIAIS (APP & CLI)"},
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
        {
            "id": "antigravity",
            "name": "Antigravity 2.0",
            "group": "Dev & CLI",
            "icon": "antigravity",
            "color": "#818cf8",
            "items": antigravity_shortcuts(),
        },
    ]

    total = sum(len(p["items"]) for p in platforms)
    payload = {
        "generatedAt": "2026-12-04",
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
