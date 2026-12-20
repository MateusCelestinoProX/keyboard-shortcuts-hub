# ⌘ Shortcuts Hub

Catálogo visual ultra-minimalista de atalhos de teclado e comandos por plataforma, com interface em vidro estilo **Binaural Pro**, **Background Engine WebGL** (37 shaders + galerias) e empacotamento nativo **Android APK** offline.

---

## 📦 Plataformas & Cobertura (`906` itens em `13` plataformas)

| Plataforma | Itens | Categorias |
| :--- | :---: | :--- |
| **Apple macOS** | 72 | `THOR — ALTERNADOR DE APPS` (15), `ESPECIAIS & PERIFÉRICOS` (17), `APPLE MAC OS` (30), `SLEEP, OFF, SHOTDOWN` (10) |
| **Finder** | 66 | `Finder and System Shortcuts` |
| **Spotlight** | 11 | `SPOTLIGTH` |
| **Terminal** | 98 | Janelas e abas, Editar linha de comando, Selecionar e buscar texto, Marcas e favoritos, Outros |
| **Disk Utility** | 11 | `DISK UTILITY` |
| **VS Code** | 114 | General, Basic editing, Multi-cursor, Search & replace, Rich languages, Navigation, Editor/File management, Display, Debug, Integrated terminal |
| **Brave** | 55 | `BRAVE` |
| **!Bangs** | 19 | `Custom Bangs` (`custombangs.json`) |
| **Google Drive** | 51 | Navegação, Seleção, Mover, Ações, Criação, Menus, Preview |
| **Google Photos** | 17 | Geral, Edição de Fotos, Ações |
| **Notion** | 200 | 11 categorias de atalhos (`117`) + `Fórmulas` (`83`) |
| **Telegram** | 31 | `CHAT`, `SEARCH`, `MARKDOWN`, `OTHERS`, `MOUSE`, `GESTURES` (Mac & Windows) |
| **Antigravity 2.0** | 161 | `ANTIGRAVITY APP` (Navegação, Paletas, Side Panel, Split View, Composer, Voz), `IDE & EXTENSÕES`, `CLI (agy)` (Global, Subagents, Swarm, Artifacts, `/diff`, `/codesearch`, `/resume`, Vim Mode), `SLASH COMMANDS` |

---

## ✨ Interface & Background Engine (Binaural Pro)

- **Home em Heros Simétricas**: Grid 4×3 minimalista exibindo apenas ícone SVG e título por plataforma.
- **Deck Centralizado em Vidro**: Ao clicar em qualquer Hero, abre o modal centralizado (`backdrop-filter: blur(48px) saturate(220%)`) com os comandos separados por categoria e cópia em 1 clique (`Esc` fecha).
- **Widget Discreto no Canto**: Botão pulsante no canto inferior direito com acesso completo ao motor de backgrounds do **Binaural Pro**:
  - **37 Shaders WebGL** (`OGL` + `Three.js`) e modo rotativo `Todos os 37 Shaders` (`galaxybits`)
  - **5 Galerias Fotográficas** locais em `backgrounds/` (`gym`, `flowers`, `red`, `soft`, `motivation`)
  - **Modos Especiais**: `Aleatório Dinâmico`, `Cinematic Video` e `API Background`
  - **Controles de Atmosfera**: `Blur` (`0–25px`) e `Dim` (`0–90%`) persistidos em `localStorage`

---

## 🌐 Executar Localmente (Web)

```bash
python3 -m http.server 8765 --bind 0.0.0.0
# Abrir http://localhost:8765/index.html
```

Para re-extrair a base do export do Notion (`~/Downloads/keyboard notion`):

```bash
python3 extract_data.py
```

---

## 📱 Build Android Nativo (`com.shortcutshub.app`)

O wrapper Android (`android/`) usa `WebViewAssetLoader` (`https://appassets.androidplatform.net/assets/index.html`) para servir toda a aplicação offline com suporte a ES Modules, WebGL e botão Voltar nativo.

```bash
# Compilar APK release (shortcuts-hub-release.apk)
./build_android_apk.sh

# Compilar, instalar (--user 0) e abrir no aparelho conectado via ADB
./build_android_apk.sh --install
```
