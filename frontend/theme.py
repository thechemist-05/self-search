"""Visual identity for the Shelf Sense UI: "Emerald brass", in light and dark.

Ivory (light) or deep green-black (dark) surfaces, one emerald accent for actions and
selection, brass for the few things that earn a highlight (the top pick, the hero
label). Every colour is a CSS variable, so one stylesheet serves both modes; ``css(mode)``
emits the variables for the chosen mode plus the shared rules.

One colour = one job:
  accent (emerald) -> actions, links, focus, selection
  brass            -> the top pick and the hero label
  ok / warn / bad  -> verified claims / caution (estimates, fallbacks) / problems
  neutrals         -> bg, surface (cards, inputs), raised (image wells, quotes), text, line

Fonts: Geist and Geist Mono (SIL OFL 1.1), stored in ``frontend/static/fonts`` and served
by Streamlit's static file server, so the UI stays fully offline.

Every text/background pair in ``TEXT_PAIRS`` meets WCAG AA (4.5:1) and every non-text
pair in ``UI_PAIRS`` meets 3:1, in both modes; the test suite enforces both.

Motion: one easing curve; cards and the hero rise in once when they appear; hover and
press feedback on everything clickable. ``prefers-reduced-motion`` turns all of it off.
"""

from __future__ import annotations

# Light mode. ``.streamlit/config.toml`` mirrors these for Streamlit's own widgets.
PALETTE = {
    "bg": "#F8F7F2",
    "surface": "#FFFFFF",
    "raised": "#F0EFE7",
    "text": "#141A17",
    "text_muted": "#59645E",
    "line": "#E2E3DA",            # hairline card outlines (not a control boundary)
    "border": "#7D8882",          # input/control boundaries (>= 3:1)
    "accent": "#0F6B54",
    "accent_hover": "#0B5745",
    "accent_text": "#0D5E4A",     # accent used as text on light surfaces
    "accent_tint": "#E1F0E9",
    "on_accent": "#FFFFFF",
    "brass": "#A8792A",
    "brass_text": "#7A5716",
    "brass_tint": "#F5ECDA",
    "ok_text": "#11663F",
    "ok_tint": "#E1F2E8",
    "warn_text": "#7A5300",
    "warn_tint": "#FBF0D3",
    "bad_text": "#A8322A",
    "bad_tint": "#FBE7E4",
    "shadow": "20, 26, 23",       # rgb triplet for shadows
}

PALETTE_DARK = {
    "bg": "#0E1311",
    "surface": "#151C19",
    "raised": "#1C2521",
    "text": "#ECF1EE",
    "text_muted": "#9BA9A2",
    "line": "#26302C",
    "border": "#62716A",
    "accent": "#4FC59C",
    "accent_hover": "#6BD3AD",
    "accent_text": "#5ED0A7",
    "accent_tint": "#16302A",
    "on_accent": "#0B1310",
    "brass": "#D6B06A",
    "brass_text": "#DDB872",
    "brass_tint": "#2A2416",
    "ok_text": "#6FD5A0",
    "ok_tint": "#132B21",
    "warn_text": "#E8BE62",
    "warn_tint": "#2B2414",
    "bad_text": "#F08A80",
    "bad_tint": "#33191A",
    "shadow": "0, 0, 0",
}

PALETTES = {"light": PALETTE, "dark": PALETTE_DARK}

# (foreground, background) pairs that carry text -> must be >= 4.5:1 in every mode.
TEXT_PAIRS = (
    [("text", bg) for bg in ("bg", "surface", "raised", "accent_tint", "ok_tint", "warn_tint", "bad_tint", "brass_tint")]
    + [("text_muted", bg) for bg in ("bg", "surface", "raised")]
    + [("on_accent", "accent"), ("on_accent", "accent_hover"),
       ("accent_text", "bg"), ("accent_text", "surface"), ("accent_text", "accent_tint"),
       ("brass_text", "bg"), ("brass_text", "surface"), ("brass_text", "brass_tint"),
       ("ok_text", "ok_tint"), ("ok_text", "surface"), ("warn_text", "warn_tint"), ("warn_text", "surface"),
       ("bad_text", "bad_tint"), ("bad_text", "surface")]
)
# Non-text UI: control boundaries and the focus ring -> must be >= 3:1.
UI_PAIRS = [("border", "surface"), ("border", "bg"), ("border", "raised"),
            ("accent", "surface"), ("accent", "bg"), ("accent_text", "raised")]


# ---------------------------------------------------------------------------
# Contrast
# ---------------------------------------------------------------------------

def _rgb(hex_colour: str) -> tuple[int, int, int]:
    h = hex_colour.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _luminance(hex_colour: str) -> float:
    lin = []
    for c in _rgb(hex_colour):
        v = c / 255
        lin.append(v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(fg: str, bg: str) -> float:
    """WCAG 2.1 contrast ratio between two hex colours."""
    hi, lo = sorted((_luminance(fg), _luminance(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def blend(fg: str, bg: str, alpha: float) -> str:
    """Colour of ``fg`` painted at ``alpha`` opacity over ``bg``."""
    f, b = _rgb(fg), _rgb(bg)
    return "#%02X%02X%02X" % tuple(round(alpha * x + (1 - alpha) * y) for x, y in zip(f, b))


# ---------------------------------------------------------------------------
# Stylesheet
# ---------------------------------------------------------------------------

_BUTTON = "button[data-testid^='stBaseButton']"
_PRIMARY = "button[data-testid='stBaseButton-primary'], button[data-testid='stBaseButton-primaryFormSubmit']"
_SECONDARY = ("button[data-testid='stBaseButton-secondary'], button[data-testid='stBaseButton-secondaryFormSubmit'], "
              "[data-testid='stDownloadButton'] button")


def _key(prefix: str) -> str:
    """Selector for buttons inside widgets whose key starts with ``prefix`` (Streamlit adds st-key-<key>)."""
    return f"[class*='st-key-{prefix}'] button"


def _variables(mode: str) -> str:
    p = PALETTES[mode]
    lines = [f"  --ss-{name.replace('_', '-')}: {value};" for name, value in p.items()]
    lines.append(f"  color-scheme: {mode};")
    return ":root {\n" + "\n".join(lines) + "\n}"


_RULES = f"""
:root {{
  --ss-sans: "Geist", "Source Sans", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --ss-display: "Anton", "Geist", Impact, "Arial Narrow", sans-serif;
  --ss-mono: "Geist Mono", "Source Code Pro", ui-monospace, Consolas, "Liberation Mono", monospace;
  /* Radius by size: tags 6, controls 10, cards 16 (inner = outer - padding). */
  --ss-r-tag: 6px; --ss-r: 10px; --ss-r-card: 16px;
  --ss-shadow-sm: 0 1px 2px rgba(var(--ss-shadow), .06);
  --ss-shadow-md: 0 1px 2px rgba(var(--ss-shadow), .05), 0 8px 24px -4px rgba(var(--ss-shadow), .10);
  --ss-shadow-lg: 0 2px 4px rgba(var(--ss-shadow), .05), 0 20px 40px -12px rgba(var(--ss-shadow), .22);
  --ss-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --ss-fast: 160ms; --ss-mid: 280ms; --ss-slow: 520ms;
}}

/* ---------- Canvas -------------------------------------------------------- */
[data-testid="stApp"] {{ background-color: var(--ss-bg); color: var(--ss-text); font-family: var(--ss-sans);
  transition: background-color var(--ss-mid) var(--ss-ease), color var(--ss-mid) var(--ss-ease); }}
[data-testid="stAppViewContainer"], .stMain, [data-testid="stMainBlockContainer"] {{ background: transparent; }}
/* Streamlit's top bar only holds the developer menu; hidden so it never covers the Shelf Sense header. */
[data-testid="stHeader"] {{ display: none; }}
[data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] {{ background: var(--ss-bg); }}
.block-container {{ max-width: 1280px; padding-top: 0; padding-bottom: 64px; }}
[data-testid="stMainBlockContainer"] {{ min-height: 100vh; display: flex; flex-direction: column; }}
[data-testid="stMainBlockContainer"] > div:has(> [data-testid="stVerticalBlock"]) {{ flex: 1 0 auto; display: flex; flex-direction: column; }}
[data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] {{ flex: 1 0 auto; }}
::selection {{ background: var(--ss-accent-tint); color: var(--ss-text); }}

/* ---------- Typography ------------------------------------------------- */
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button, .stApp summary {{
  font-family: var(--ss-sans); }}
.stApp p, .stApp li, .stApp label, .stMarkdown {{ color: var(--ss-text); }}
.stApp h1, .stApp h2, .stApp h3 {{ font-family: var(--ss-sans); font-weight: 600; letter-spacing: -0.02em; color: var(--ss-text); }}
.stMarkdown p, .stCaption, [data-testid="stCaptionContainer"] {{ line-height: 1.55; }}
/* Streamlit fades captions with opacity .6; the muted text colour alone meets 4.5:1. */
[data-testid="stCaptionContainer"], .stCaption p {{ color: var(--ss-text-muted); opacity: 1; }}
.ss-label {{ display: block; font-size: 13px; line-height: 20px; font-weight: 500; color: var(--ss-text-muted); margin: 0 0 6px; }}
.ss-section {{ font-size: 14px; line-height: 20px; font-weight: 600; color: var(--ss-text); margin: 28px 0 10px; }}
.stMarkdown a {{ color: var(--ss-accent-text); text-underline-offset: 3px; }}
hr, [data-testid="stDivider"] hr {{ border-color: var(--ss-line) !important; background: var(--ss-line); }}

/* ---------- Header: sticky, translucent ----------------------------------- */
[data-testid="stLayoutWrapper"]:has(> [data-testid="stHorizontalBlock"] .ss-brand) {{ position: sticky; top: 0; z-index: 50; }}
[data-testid="stHorizontalBlock"]:has(.ss-brand) {{
  flex-wrap: nowrap; padding: 14px 0; min-height: 68px;
  background: color-mix(in srgb, var(--ss-bg) 82%, transparent);
  backdrop-filter: saturate(160%) blur(14px); -webkit-backdrop-filter: saturate(160%) blur(14px);
  border-bottom: 1px solid var(--ss-line);
  transition: background-color var(--ss-mid) var(--ss-ease), border-color var(--ss-mid) var(--ss-ease);
}}
[data-testid="stMarkdownContainer"]:has(> .ss-brand) {{ margin-bottom: 0; }}
/* The brand takes the free space; the action buttons sit flush with the right margin. */
[data-testid="stHorizontalBlock"]:has(.ss-brand) > [data-testid="stColumn"] {{ flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }}
[data-testid="stHorizontalBlock"]:has(.ss-brand) > [data-testid="stColumn"]:first-child {{ flex: 1 1 auto !important; }}
[data-testid="stHorizontalBlock"]:has(.ss-brand) > [data-testid="stColumn"]:not(:first-child):not(:has(button)) {{ display: none; }}
.ss-brand {{ display: inline-flex; align-items: center; gap: 10px; font-size: 19px; font-weight: 600; line-height: 32px;
  letter-spacing: -0.02em; color: var(--ss-text); margin: 0; }}
.ss-brand-mark {{ display: inline-flex; align-items: center; justify-content: center; width: 32px; height: 32px;
  border-radius: 10px; background: var(--ss-accent); color: var(--ss-on-accent); box-shadow: var(--ss-shadow-sm);
  transition: transform var(--ss-mid) var(--ss-ease), background-color var(--ss-mid) var(--ss-ease); }}
.ss-brand:hover .ss-brand-mark {{ transform: rotate(-8deg) scale(1.06); }}
.ss-brand-mark svg {{ width: 18px; height: 18px; }}
.ss-brand-word span {{ color: var(--ss-accent-text); }}
.ss-rule {{ display: none; }}

/* ---------- Hero (before the first search) ------------------------------- */
/* A centred poster: a huge condensed headline on three staggered lines, floating objects around it. */
[data-testid="stElementContainer"]:has(.ss-hero) {{ margin-top: auto; }}
[data-testid="stLayoutWrapper"]:has(> [data-testid="stHorizontalBlock"] [class*="st-key-example-"]) {{ margin-bottom: auto; }}
.ss-hero {{ position: relative; isolation: isolate; padding: 40px 0 4px; text-align: center; --ss-mx: 0; --ss-my: 0; }}
.ss-hero::before {{ content: ""; position: absolute; z-index: -2; inset: 0 8% 10% 8%; pointer-events: none;
  background: radial-gradient(closest-side at 30% 45%, color-mix(in srgb, var(--ss-accent) 14%, transparent), transparent 75%),
              radial-gradient(closest-side at 72% 60%, color-mix(in srgb, var(--ss-brass) 12%, transparent), transparent 75%);
  filter: blur(10px); }}
.ss-eyebrow {{ display: inline-flex; align-items: center; gap: 8px; font-size: 13px; line-height: 20px; font-weight: 500;
  color: var(--ss-brass-text); background: var(--ss-brass-tint); border-radius: 999px; padding: 4px 12px 4px 10px; margin: 0 0 20px; }}
.ss-eyebrow::before {{ content: ""; width: 6px; height: 6px; border-radius: 3px; background: var(--ss-brass); }}
.stApp .ss-hero-title {{ font-family: var(--ss-display); font-weight: 400; font-size: clamp(56px, 7vw, 116px); line-height: .96;
  letter-spacing: -0.012em; color: var(--ss-text); margin: 0 auto 24px; padding: 0; display: flex; flex-direction: column; align-items: center; }}
.ss-hero [data-testid="stHeaderActionElements"], .ss-hero-title a {{ display: none !important; }}
.ss-hero-title span {{ display: block; white-space: nowrap; animation: ss-rise var(--ss-slow) var(--ss-ease) both; }}
.ss-hero-title .ss-l1 {{ translate: -5% 0; }}
.ss-hero-title .ss-l2 {{ translate: 16% 0; animation-delay: 70ms; }}
.ss-hero-title .ss-l3 {{ translate: -6% 0; color: var(--ss-accent-text); animation-delay: 140ms; }}
.stApp .ss-hero-sub {{ color: var(--ss-text-muted); font-size: 17px; line-height: 27px; max-width: 33rem; margin: 0 auto 28px; }}
.ss-hero > .ss-eyebrow, .ss-hero > .ss-hero-sub {{ animation: ss-rise var(--ss-slow) var(--ss-ease) both; }}
.ss-hero > .ss-hero-sub {{ animation-delay: 200ms; }}
/* On the home screen the search box and examples sit centred under the headline. */
[data-testid="stMainBlockContainer"]:has(.ss-hero) [class*="st-key-hero-search"] {{ max-width: 780px; margin: 0 auto; width: 100%; }}
[data-testid="stMainBlockContainer"]:has(.ss-hero) [data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) {{
  justify-content: center; max-width: 900px; margin: 0 auto; }}
[class*="st-key-hero-search"] {{ animation: ss-rise var(--ss-slow) var(--ss-ease) 260ms both; }}
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) {{ animation: ss-rise var(--ss-slow) var(--ss-ease) 320ms both; }}

/* Floating objects: each drifts with the pointer (translate) and floats on its own loop (transform). */
.ss-deco {{ position: absolute; inset: 0; z-index: -1; pointer-events: none; }}
.ss-obj {{ position: absolute; translate: calc(var(--ss-mx) * var(--depth) * -1) calc(var(--ss-my) * var(--depth) * -1);
  transition: translate 600ms var(--ss-ease); animation: ss-float 7s ease-in-out var(--delay, 0s) infinite,
  ss-pop 700ms var(--ss-ease) both; }}
@keyframes ss-float {{ 0%, 100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-12px); }} }}
@keyframes ss-pop {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}

/* Fabric swatches fanned out of a slot */
.ss-fan {{ left: -5%; top: 6%; width: 340px; height: 230px; scale: .86; transform-origin: left top; }}
@media (min-width: 1500px) {{ .ss-fan {{ left: -10%; }} .ss-tile-check {{ right: -3%; }} .ss-toggle {{ right: 4%; }} }}
.ss-slot {{ position: absolute; left: 96px; top: 118px; width: 240px; height: 76px; border-radius: 16px;
  background: linear-gradient(180deg, #2A302D, #141816); border: 1px solid rgba(255, 255, 255, .10);
  box-shadow: 0 18px 36px -12px rgba(var(--ss-shadow), .45), inset 0 1px 0 rgba(255, 255, 255, .14); }}
.ss-slot::after {{ content: ""; position: absolute; inset: 7px; border-radius: 10px; background: #0B0E0D;
  box-shadow: inset 0 2px 6px rgba(0, 0, 0, .6); }}
.ss-swatch {{ position: absolute; width: 132px; height: 172px; border-radius: 16px; overflow: hidden;
  box-shadow: 0 1px 0 rgba(255, 255, 255, .35) inset, 0 22px 40px -16px rgba(var(--ss-shadow), .45), 0 2px 6px rgba(var(--ss-shadow), .12); }}
.ss-swatch::before {{ content: ""; position: absolute; inset: 0;
  background: linear-gradient(125deg, rgba(255, 255, 255, .38) 0%, rgba(255, 255, 255, 0) 38%, rgba(0, 0, 0, .14) 100%); }}
.ss-swatch span {{ position: absolute; left: 12px; top: 12px; font-family: var(--ss-display); font-size: 22px; line-height: 1;
  letter-spacing: .01em; color: rgba(255, 255, 255, .92); text-shadow: 0 1px 2px rgba(0, 0, 0, .25); }}
.ss-sw-zari {{ left: 0; top: 0; rotate: -16deg;
  background: repeating-linear-gradient(135deg, #E9C46A 0 6px, #C9972F 6px 9px, #F3D98B 9px 14px); }}
.ss-sw-cotton {{ left: 54px; top: 14px; rotate: -7deg;
  background: repeating-linear-gradient(0deg, #F4F1EA 0 3px, #E7E2D6 3px 4px), #F4F1EA; }}
.ss-sw-cotton span {{ color: rgba(40, 36, 28, .7); text-shadow: none; }}
.ss-sw-emerald {{ left: 112px; top: 30px; rotate: 4deg; background: radial-gradient(120% 90% at 20% 10%, #2E9C77, #0F6B54 55%, #08402F); }}
.ss-sw-silk {{ left: 172px; top: 44px; rotate: 13deg;
  background: linear-gradient(160deg, #D7263D 0%, #A3122A 45%, #6E0A1C 100%); }}
.ss-sw-silk::after {{ content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 22px;
  background: repeating-linear-gradient(90deg, #E9C46A 0 8px, #B8862B 8px 11px); opacity: .95; }}
.ss-cursor {{ left: 15%; top: 52%; width: 56px; height: 56px; color: var(--ss-text);
  filter: drop-shadow(0 10px 14px rgba(var(--ss-shadow), .35)); }}
.ss-cursor svg {{ width: 100%; height: 100%; }}
.ss-chipf {{ left: 4%; top: 72%; display: inline-flex; align-items: center; gap: 8px; padding: 10px 14px 10px 12px; border-radius: 999px;
  background: var(--ss-surface); color: var(--ss-text); font-size: 15px; font-weight: 500; rotate: -4deg;
  border: 1px solid var(--ss-line); box-shadow: 0 16px 32px -14px rgba(var(--ss-shadow), .35); }}
.ss-chipf i {{ width: 10px; height: 10px; border-radius: 5px; background: var(--ss-accent); }}
.ss-chipf b {{ font-weight: 500; color: var(--ss-text-muted); }}

/* The "exact matches" toggle */
.ss-toggle {{ right: 9%; top: 10%; width: 128px; height: 66px; border-radius: 33px; rotate: 6deg;
  background: linear-gradient(180deg, color-mix(in srgb, var(--ss-accent) 78%, #fff), var(--ss-accent));
  box-shadow: inset 0 2px 4px rgba(255, 255, 255, .35), inset 0 -3px 6px rgba(0, 0, 0, .18), 0 20px 36px -14px rgba(var(--ss-shadow), .5),
              0 0 0 6px color-mix(in srgb, var(--ss-surface) 85%, transparent); }}
.ss-toggle i {{ position: absolute; right: 7px; top: 7px; width: 52px; height: 52px; border-radius: 26px;
  background: radial-gradient(circle at 35% 30%, #fff, #E9ECEA 70%); box-shadow: 0 6px 12px rgba(0, 0, 0, .22); }}

/* Tiles */
.ss-tile {{ width: 92px; height: 92px; border-radius: 22px; display: flex; align-items: center; justify-content: center;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, .22), 0 24px 40px -16px rgba(var(--ss-shadow), .5); }}
.ss-tile svg {{ width: 42px; height: 42px; }}
.ss-tile-lens {{ right: 17%; top: 52%; rotate: -10deg; background: linear-gradient(160deg, #2E3532, #121614); color: var(--ss-brass);
  border: 1px solid rgba(255, 255, 255, .12); }}
.ss-tile-ref {{ right: 9%; top: 58%; rotate: 5deg; width: 100px; height: 100px;
  background: color-mix(in srgb, var(--ss-surface) 62%, transparent); border: 1px solid color-mix(in srgb, var(--ss-text) 10%, transparent);
  backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }}
.ss-tile-ref span {{ font-family: var(--ss-mono); font-size: 30px; font-weight: 600; color: var(--ss-accent-text); letter-spacing: -0.02em; }}
.ss-tile-check {{ right: 2%; top: 66%; rotate: 12deg; background: linear-gradient(150deg, #3FB68B, #0F6B54 60%, #0B4F3E); color: #fff; }}
@keyframes ss-rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
@keyframes ss-fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}

/* ---------- Buttons ---------------------------------------------------- */
{_BUTTON} {{
  border-radius: var(--ss-r); font-weight: 500; min-height: 40px; height: auto;
  padding: 8px 16px; line-height: 20px; white-space: normal; overflow-wrap: anywhere;
  transition: background-color var(--ss-fast) var(--ss-ease), border-color var(--ss-fast) var(--ss-ease),
              color var(--ss-fast) var(--ss-ease), box-shadow var(--ss-fast) var(--ss-ease), transform var(--ss-fast) var(--ss-ease);
}}
{_BUTTON}:active {{ transform: scale(.97); }}
{_BUTTON} p {{ white-space: normal; }}
{_PRIMARY} {{ background: var(--ss-accent); border: 1px solid var(--ss-accent); color: var(--ss-on-accent);
  box-shadow: var(--ss-shadow-sm), inset 0 1px 0 rgba(255, 255, 255, .14); }}
{_PRIMARY} p, {_PRIMARY} span {{ color: var(--ss-on-accent); }}
{_PRIMARY.replace(", ", ":hover, ")}:hover {{ background: var(--ss-accent-hover); border-color: var(--ss-accent-hover);
  color: var(--ss-on-accent); box-shadow: 0 6px 18px -6px color-mix(in srgb, var(--ss-accent) 60%, transparent); transform: translateY(-1px); }}
{_SECONDARY} {{ background: var(--ss-surface); border: 1px solid var(--ss-line); color: var(--ss-text); box-shadow: var(--ss-shadow-sm); }}
{_SECONDARY} p, {_SECONDARY} span {{ color: inherit; }}
{_SECONDARY.replace(", ", ":hover, ")}:hover {{ border-color: var(--ss-accent); color: var(--ss-accent-text); background: var(--ss-surface); }}

/* Quiet (text) buttons: theme toggle, new search, cancel */
{_key('cancel-ask')}, {_key('new-search')}, {_key('theme-toggle')} {{
  background: transparent; border: 1px solid transparent; color: var(--ss-text-muted); min-height: 36px; box-shadow: none; padding: 6px 12px;
  white-space: nowrap;
}}
{_key('cancel-ask')} p, {_key('new-search')} p, {_key('theme-toggle')} p {{ white-space: nowrap; }}
{_key('cancel-ask')}:hover, {_key('new-search')}:hover, {_key('theme-toggle')}:hover {{
  background: var(--ss-raised); border-color: var(--ss-line); color: var(--ss-text); transform: none; }}
{_key('theme-toggle')} [data-testid="stIconMaterial"] {{ transition: transform var(--ss-mid) var(--ss-ease); }}
{_key('theme-toggle')}:hover [data-testid="stIconMaterial"] {{ transform: rotate(-24deg); }}
/* Example queries: soft chips that lift on hover */
{_key('example-')}, {_key('broaden-')} {{ min-height: 36px; padding: 6px 14px; font-weight: 400; border-radius: 999px; }}
{_key('example-')}:hover, {_key('broaden-')}:hover {{ transform: translateY(-2px); box-shadow: var(--ss-shadow-md);
  border-color: var(--ss-accent); color: var(--ss-accent-text); background: var(--ss-accent-tint); }}
/* Removable filter chips */
{_key('chip-')} {{ border-radius: 999px; min-height: 32px; padding: 4px 12px; font-weight: 500; box-shadow: none;
  background: var(--ss-accent-tint); border: 1px solid transparent; color: var(--ss-accent-text); }}
{_key('chip-')}:hover {{ background: var(--ss-bad-tint); color: var(--ss-bad-text); border-color: transparent; }}

/* Disabled: muted fill + dashed border, label still readable */
{_BUTTON}:disabled, {_BUTTON}[disabled] {{
  background: var(--ss-raised) !important; color: var(--ss-text-muted) !important;
  border: 1px dashed var(--ss-border) !important; cursor: not-allowed; opacity: 1; box-shadow: none; transform: none;
}}
[data-testid="stApp"][data-test-script-state="running"] {_PRIMARY.split(", ")[0]},
[data-testid="stApp"][data-test-script-state="running"] {_PRIMARY.split(", ")[1]} {{ cursor: progress; opacity: .85; }}

/* ---------- Focus: always visible for keyboard users -------------------- */
.stApp :is(button, a, input, textarea, summary, [role="tab"], [role="checkbox"], [role="switch"], [role="option"]):focus-visible {{
  outline: 3px solid var(--ss-accent) !important; outline-offset: 2px !important;
}}
.stApp label:has(input:focus-visible) {{ outline: 3px solid var(--ss-accent); outline-offset: 2px; border-radius: var(--ss-r); }}
.stApp :is(.stMain, [data-testid="stTable"], [tabindex]:not(button, a, input, textarea, summary)):focus-visible {{
  outline: 3px solid var(--ss-accent) !important; outline-offset: -3px !important;
}}

/* ---------- Inputs ---------------------------------------------------- */
[data-testid="stWidgetLabel"] p {{ font-weight: 500; color: var(--ss-text); }}
.stApp :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]), .stApp [data-baseweb="base-input"], .stApp [data-baseweb="select"] > div,
.stApp [data-baseweb="textarea"] {{ background: var(--ss-surface); border-radius: var(--ss-r); }}
.stApp :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]), .stApp [data-baseweb="select"] > div {{ border: 1px solid var(--ss-border);
  transition: border-color var(--ss-fast) var(--ss-ease), box-shadow var(--ss-fast) var(--ss-ease), background-color var(--ss-mid) var(--ss-ease); }}
.stApp :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]):hover {{ border-color: var(--ss-text-muted); }}
.stApp :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]):focus-within, .stApp [data-baseweb="select"] > div:focus-within {{
  border-color: var(--ss-accent); box-shadow: 0 0 0 4px color-mix(in srgb, var(--ss-accent) 22%, transparent);
}}
.stApp input, .stApp textarea {{ color: var(--ss-text); caret-color: var(--ss-accent); background-color: transparent; }}
.stApp [data-baseweb="base-input"], .stApp :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]), .stApp [data-baseweb="input"] > div {{ background-color: var(--ss-surface); }}
.stApp input::placeholder, .stApp textarea::placeholder {{ color: var(--ss-text-muted); opacity: 1; }}
[class*="st-key-hero-query"] input {{ font-size: 17px; min-height: 52px; padding-left: 18px; }}
[class*="st-key-hero-query"] :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]) {{ border-radius: 14px; box-shadow: var(--ss-shadow-md); }}
[class*="st-key-hero-search"] {_PRIMARY.split(", ")[1]} {{ min-height: 56px; border-radius: 14px; font-size: 16px; }}
/* "/" focuses the search box: the hint sits inside the field */
[class*="st-key-hero-query"] :is([data-baseweb="input"], [data-testid="stTextInputRootElement"])::after {{ content: "/"; font-family: var(--ss-mono); font-size: 12px; line-height: 20px;
  color: var(--ss-text-muted); border: 1px solid var(--ss-line); border-bottom-width: 2px; border-radius: 6px; padding: 0 7px;
  margin-right: 14px; align-self: center; transition: opacity var(--ss-fast) var(--ss-ease); }}
[class*="st-key-hero-query"] :is([data-baseweb="input"], [data-testid="stTextInputRootElement"]):focus-within::after {{ opacity: 0; }}
/* Compare checkbox: same height and radius as the button beside it */
[class*="st-key-cmp-"] label {{ border: 1px solid var(--ss-line); border-radius: var(--ss-r); padding: 8px 12px;
  background: var(--ss-surface); width: 100%; min-height: 40px; align-items: center; gap: 8px; box-shadow: var(--ss-shadow-sm);
  transition: background-color var(--ss-fast) var(--ss-ease), border-color var(--ss-fast) var(--ss-ease); }}
[class*="st-key-cmp-"] label:hover {{ border-color: var(--ss-accent); }}
[class*="st-key-cmp-"] label:has(input:checked) {{ background: var(--ss-accent-tint); border-color: var(--ss-accent); }}
[class*="st-key-cmp-"] label p {{ white-space: normal; overflow: visible; text-overflow: clip; font-weight: 500; }}
/* Checkbox and toggle marks in the accent */
.stApp [data-baseweb="checkbox"] span:has(+ input:checked), .stApp label:has(input:checked) > span:first-child {{
  background-color: var(--ss-accent) !important; border-color: var(--ss-accent) !important; }}

/* ---------- Alerts: soft tint, coloured icon, no heavy rule ------------- */
[data-testid="stAlertContainer"] {{ border-radius: var(--ss-r); border: 1px solid transparent; animation: ss-fade var(--ss-mid) var(--ss-ease) both; }}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) {{ background: var(--ss-warn-tint); }}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) {{ background: var(--ss-bad-tint); }}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) {{ background: var(--ss-accent-tint); }}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) {{ background: var(--ss-ok-tint); }}
[data-testid="stAlertContentWarning"], [data-testid="stAlertContentWarning"] p {{ color: var(--ss-warn-text); }}
[data-testid="stAlertContentError"], [data-testid="stAlertContentError"] p {{ color: var(--ss-bad-text); }}
[data-testid="stAlertContentInfo"], [data-testid="stAlertContentInfo"] p {{ color: var(--ss-accent-text); }}
[data-testid="stAlertContentSuccess"], [data-testid="stAlertContentSuccess"] p {{ color: var(--ss-ok-text); }}

/* ---------- Filter row, asking bar, answer ------------------------------ */
.ss-filter {{ display: inline-block; padding: 5px 12px; border-radius: 999px; font-size: 14px; line-height: 20px;
  font-weight: 500; background: var(--ss-surface); border: 1px solid var(--ss-line); color: var(--ss-text); white-space: nowrap;
  animation: ss-fade var(--ss-mid) var(--ss-ease) both; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] :is([class*="st-key-chip-"], .ss-filter, [class*="st-key-broaden-"])) {{
  flex-wrap: wrap; gap: 8px !important; margin-top: 4px; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] :is([class*="st-key-chip-"], .ss-filter, [class*="st-key-broaden-"])) > [data-testid="stColumn"] {{
  flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }}
.ss-asking {{ background: var(--ss-accent-tint); color: var(--ss-accent-text); border-radius: var(--ss-r);
  padding: 10px 14px; font-size: 15px; animation: ss-rise var(--ss-mid) var(--ss-ease) both; }}
.ss-asking b {{ color: var(--ss-text); font-weight: 600; }}
.ss-results-head {{ display: flex; align-items: baseline; gap: 14px; flex-wrap: wrap; margin: 36px 0 12px;
  animation: ss-rise var(--ss-slow) var(--ss-ease) both; }}
.ss-query {{ font-size: clamp(26px, 2.8vw, 36px); line-height: 1.15; font-weight: 600; color: var(--ss-text); letter-spacing: -0.03em; }}
.ss-count {{ font-family: var(--ss-mono); font-size: 13px; color: var(--ss-text-muted); font-variant-numeric: tabular-nums;
  background: var(--ss-raised); border-radius: 999px; padding: 2px 10px; }}
.ss-summary {{ position: relative; background: var(--ss-surface); border: 1px solid var(--ss-line); border-radius: var(--ss-r-card);
  padding: 16px 20px 16px 24px; margin: 8px 0 24px; max-width: 84ch; box-shadow: var(--ss-shadow-sm); overflow: hidden;
  animation: ss-rise var(--ss-slow) var(--ss-ease) both; }}
.ss-summary::before {{ content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 4px;
  background: linear-gradient(180deg, var(--ss-accent), var(--ss-brass)); }}
.ss-summary p {{ margin: 4px 0 0; color: var(--ss-text); font-size: 16px; line-height: 26px; }}

/* ---------- Chips, tags and badges ------------------------------------- */
.ss-chips {{ display: flex; flex-wrap: wrap; gap: 4px; margin: 4px 0 8px; }}
.ss-chip {{ display: inline-block; padding: 2px 8px; border-radius: var(--ss-r-tag); font-size: 12.5px; line-height: 18px;
  font-weight: 500; border: 1px solid var(--ss-line); background: var(--ss-surface); color: var(--ss-text);
  max-width: 100%; overflow-wrap: anywhere; }}  /* long source feature text wraps instead of overflowing */
.ss-chip-ok {{ background: var(--ss-ok-tint); border-color: transparent; color: var(--ss-ok-text); }}
.ss-chip-warn {{ background: var(--ss-warn-tint); border-color: transparent; color: var(--ss-warn-text); }}
.ss-chip-bad {{ background: var(--ss-bad-tint); border-color: transparent; color: var(--ss-bad-text); }}
.ss-claim .ss-chip-ok::before, .ss-claim .ss-chip-warn::before, .ss-claim .ss-chip-bad::before {{
  content: ""; display: inline-block; width: 6px; height: 6px; border-radius: 3px; background: currentColor;
  margin-right: 6px; vertical-align: 2px; }}
.ss-price-note {{ font-size: 12.5px; line-height: 20px; color: var(--ss-text-muted); vertical-align: middle; }}
.ss-badge {{ position: absolute; top: 12px; left: 12px; z-index: 2; display: inline-flex; align-items: center; gap: 6px;
  font-size: 12px; line-height: 18px; font-weight: 600; padding: 3px 10px; border-radius: 999px;
  background: var(--ss-brass-tint); color: var(--ss-brass-text); box-shadow: var(--ss-shadow-sm); }}
.ss-badge::before {{ content: ""; width: 6px; height: 6px; border-radius: 3px; background: var(--ss-brass); }}
.ss-ref {{ display: inline-block; font-family: var(--ss-mono); font-size: 11.5px; line-height: 16px; font-weight: 500;
  padding: 1px 6px; border-radius: 5px; border: 1px solid var(--ss-line); background: var(--ss-raised);
  color: var(--ss-text-muted); font-variant-numeric: tabular-nums; vertical-align: 1px; margin-right: 3px; }}
.ss-cite {{ white-space: nowrap; }}
.ss-cite-none {{ font-size: 13px; color: var(--ss-text-muted); }}
.ss-review-meta {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-size: 13px; line-height: 20px;
  color: var(--ss-text-muted); margin: 12px 0 6px; }}

/* ---------- Product cards ---------------------------------------------- */
[class*="st-key-card-"] {{
  position: relative; background: var(--ss-surface); border: 1px solid var(--ss-line) !important; height: 100%;
  border-radius: var(--ss-r-card) !important; padding: 10px 10px 12px !important; box-shadow: var(--ss-shadow-sm);
  animation: ss-rise var(--ss-slow) var(--ss-ease) both;
  transition: box-shadow var(--ss-mid) var(--ss-ease), border-color var(--ss-mid) var(--ss-ease),
              transform var(--ss-mid) var(--ss-ease), background-color var(--ss-mid) var(--ss-ease);
}}
[data-testid="stColumn"]:nth-child(2) [class*="st-key-card-"] {{ animation-delay: 70ms; }}
[data-testid="stColumn"]:nth-child(3) [class*="st-key-card-"] {{ animation-delay: 140ms; }}
[class*="st-key-card-"]:hover {{ box-shadow: var(--ss-shadow-lg); border-color: color-mix(in srgb, var(--ss-accent) 35%, var(--ss-line)) !important;
  transform: translateY(-4px); }}
.ss-media {{ position: relative; border-radius: 8px; overflow: hidden; display: flex; align-items: center; justify-content: center;
  background: #F4F3EE; aspect-ratio: 1 / 1; width: 100%; padding: 16px; box-sizing: border-box; }}
.ss-media img {{ display: block; width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply;
  transition: transform var(--ss-slow) var(--ss-ease); }}
[class*="st-key-card-"]:hover .ss-media img {{ transform: scale(1.06); }}
.ss-title {{ font-size: 15px; font-weight: 500; line-height: 21px; margin: 12px 2px 6px; color: var(--ss-text);
  display: -webkit-box; -webkit-line-clamp: 2; line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
  min-height: 42px; max-height: 42px; overflow-wrap: anywhere; }}
.ss-price {{ display: inline-block; font-size: 20px; line-height: 28px; font-weight: 600;
  color: var(--ss-text); letter-spacing: -0.02em; font-variant-numeric: tabular-nums; margin: 0 8px 0 2px; vertical-align: middle; }}
.ss-meta {{ color: var(--ss-text-muted); font-size: 13.5px; line-height: 20px; margin: 0 2px; font-variant-numeric: tabular-nums; }}
.ss-details {{ color: var(--ss-text-muted); font-size: 13.5px; line-height: 20px; margin: 0 2px; min-height: 20px;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.ss-claim {{ margin: 4px 2px 8px; line-height: 20px; color: var(--ss-text); font-size: 14px; }}
.ss-claim .ss-chip {{ margin-right: 4px; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-card-"]) {{ flex-wrap: wrap; row-gap: 24px; align-items: stretch; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-card-"]) > [data-testid="stColumn"] {{
  flex: 1 1 15rem !important; min-width: min(15rem, 100%) !important; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-card-"]) > [data-testid="stColumn"]:empty {{ display: none; }}
[data-testid="stColumn"] > [data-testid="stVerticalBlock"]:has(> [data-testid="stLayoutWrapper"] > [class*="st-key-card-"]),
[data-testid="stColumn"] > [data-testid="stVerticalBlock"]:has(> [class*="st-key-card-"]) {{ height: 100%; }}
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-card-"]) {{ height: 100%; }}
[class*="st-key-card-"] [data-testid="stHorizontalBlock"],
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) {{ flex-wrap: wrap; row-gap: 8px; }}
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) {{ column-gap: 8px !important; }}
[class*="st-key-card-"] [data-testid="stHorizontalBlock"] {{ column-gap: 8px !important; }}
[class*="st-key-card-"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {{ flex: 1 1 7.5rem !important; min-width: min(7.5rem, 100%) !important; }}
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) > [data-testid="stColumn"] {{ flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }}

/* ---------- Loading placeholders: shimmer while a request runs ---------- */
.ss-loading {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(15rem, 1fr)); gap: 24px; margin: 16px 0; }}
.ss-skel {{ background: var(--ss-surface); border: 1px solid var(--ss-line); border-radius: var(--ss-r-card); padding: 10px; }}
.ss-skel i {{ display: block; border-radius: 8px;
  background: linear-gradient(100deg, var(--ss-raised) 30%, color-mix(in srgb, var(--ss-raised) 40%, var(--ss-surface)) 50%, var(--ss-raised) 70%);
  background-size: 300% 100%; animation: ss-shimmer 1.4s linear infinite; }}
.ss-skel i:first-child {{ aspect-ratio: 1 / 1; margin-bottom: 14px; }}
.ss-skel i + i {{ height: 12px; margin: 10px 2px; width: 80%; }}
.ss-skel i:last-child {{ width: 45%; }}
@keyframes ss-shimmer {{ from {{ background-position: 100% 0; }} to {{ background-position: 0 0; }} }}
.stApp .ss-progress {{ display: flex; align-items: center; gap: 10px; color: var(--ss-text-muted); font-size: 15px; }}
.ss-progress::before {{ content: ""; width: 8px; height: 8px; border-radius: 4px; background: var(--ss-accent);
  animation: ss-beat 1.2s var(--ss-ease) infinite; }}
@keyframes ss-beat {{ 0%, 100% {{ opacity: .35; transform: scale(.8); }} 50% {{ opacity: 1; transform: scale(1.1); }} }}

/* ---------- Evidence, expanders, tables, toggles ------------------------ */
.stApp [data-testid="stMarkdownContainer"] blockquote {{ position: relative; background: var(--ss-raised); border: none;
  border-radius: var(--ss-r); padding: 10px 14px 10px 30px; margin: 0 0 10px; color: var(--ss-text); opacity: 1; }}
.stApp [data-testid="stMarkdownContainer"] blockquote::before {{ content: "“"; position: absolute; left: 10px; top: 4px;
  font-size: 28px; line-height: 1; color: var(--ss-accent-text); font-weight: 600; }}
.stApp [data-testid="stMarkdownContainer"] blockquote p {{ font-size: 14.5px; line-height: 22px; color: var(--ss-text); margin: 0; }}
[data-testid="stExpander"] details {{ background: var(--ss-surface); border: 1px solid var(--ss-line); border-radius: var(--ss-r);
  transition: border-color var(--ss-fast) var(--ss-ease), background-color var(--ss-mid) var(--ss-ease); }}
[data-testid="stExpander"] details:hover {{ border-color: color-mix(in srgb, var(--ss-accent) 40%, var(--ss-line)); }}
[data-testid="stExpander"] summary {{ color: var(--ss-text); background: transparent !important; border-radius: var(--ss-r);
  transition: background-color var(--ss-fast) var(--ss-ease); }}
[data-testid="stExpander"] summary:hover {{ background: var(--ss-raised) !important; }}
[data-testid="stExpander"] summary:hover, [data-testid="stExpander"] summary:hover p {{ color: var(--ss-accent-text); }}
[data-testid="stExpander"] summary p {{ font-weight: 500; color: var(--ss-text); }}
[data-testid="stExpander"] summary svg {{ transition: transform var(--ss-mid) var(--ss-ease); }}
[data-testid="stExpander"] details[open] > summary svg {{ transform: rotate(90deg); }}
[data-testid="stExpanderDetails"] {{ animation: ss-fade var(--ss-mid) var(--ss-ease) both; }}
[data-testid="stTable"] {{ overflow-x: auto; max-width: 100%; animation: ss-rise var(--ss-slow) var(--ss-ease) both; }}
[data-testid="stTable"] table {{ border-collapse: separate; border-spacing: 0; border: 1px solid var(--ss-line);
  border-radius: var(--ss-r-card); overflow: hidden; background: var(--ss-surface); font-variant-numeric: tabular-nums; }}
[data-testid="stTable"] th, [data-testid="stTable"] td {{ color: var(--ss-text); border-color: var(--ss-line) !important; }}
[data-testid="stTable"] thead th {{ background: var(--ss-raised); font-weight: 600; }}
[data-testid="stTable"] tbody tr:nth-child(even) td, [data-testid="stTable"] tbody tr:nth-child(even) th {{
  background: color-mix(in srgb, var(--ss-raised) 45%, var(--ss-surface)); }}
[data-testid="stTable"] tbody td:first-child, [data-testid="stTable"] tbody th {{ font-weight: 500; }}
[data-testid="stTooltipContent"], [data-baseweb="tooltip"] > div {{ background: var(--ss-text) !important; color: var(--ss-bg) !important;
  border-radius: 8px !important; }}
[data-testid="stCheckbox"] label > span:first-child {{ background-color: var(--ss-surface) !important; border-color: var(--ss-border) !important; }}
[data-testid="stCheckbox"] label:has(input:checked) > span:first-child {{ background-color: var(--ss-accent) !important; border-color: var(--ss-accent) !important; }}
[data-testid="stCheckbox"] label:has(input:checked) > span:first-child svg, [data-testid="stCheckbox"] label:has(input:checked) > span:first-child path {{
  color: var(--ss-on-accent); fill: var(--ss-on-accent); }}

/* ---------- Chat elements (kept accessible if used) ---------------------- */
[data-testid="stChatMessageAvatarUser"] {{ background-color: var(--ss-brass-text) !important; color: #fff !important; }}
[data-testid="stChatMessageAvatarAssistant"] {{ background-color: var(--ss-accent) !important; color: var(--ss-on-accent) !important; }}

/* ---------- Medium screens: keep the objects clear of the headline ---- */
@media (max-width: 1100px) {{
  .ss-fan {{ left: -6%; top: 4%; scale: .72; }}
  .ss-cursor {{ left: 8%; }}
  .ss-chipf {{ top: 80%; }}
  .ss-toggle {{ right: 2%; top: 2%; scale: .8; }}
  .ss-tile-lens {{ right: 9%; top: 62%; scale: .8; }}
  .ss-tile-ref {{ right: 1%; top: 46%; scale: .8; }}
  .ss-tile-check {{ display: none; }}
}}

/* ---------- Small screens --------------------------------------------- */
@media (max-width: 640px) {{
  .block-container {{ padding-left: 16px; padding-right: 16px; }}
  [data-testid="stHorizontalBlock"]:has(.ss-brand) {{ padding: 10px 0; gap: 4px !important; }}
  [data-testid="stHorizontalBlock"]:has(.ss-brand) > [data-testid="stColumn"] {{ flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }}
  [data-testid="stHorizontalBlock"]:has(.ss-brand) > [data-testid="stColumn"]:first-child {{ flex: 1 1 auto !important; }}
  /* Icon-only on phones; the label stays available to screen readers. */
  {_key('theme-toggle')} p, {_key('new-search')} p {{ position: absolute; width: 1px; height: 1px; overflow: hidden;
    clip: rect(0 0 0 0); white-space: nowrap; }}
  .ss-hero {{ padding-top: 24px; }}
  .ss-hero-title .ss-l1, .ss-hero-title .ss-l2, .ss-hero-title .ss-l3 {{ translate: 0 0; }}
  .stApp .ss-hero-sub {{ font-size: 16px; line-height: 24px; }}
  .ss-deco {{ display: none; }}
  .stApp .ss-hero-title {{ font-size: 56px; }}
  [class*="st-key-hero-query"] :is([data-baseweb="input"], [data-testid="stTextInputRootElement"])::after {{ display: none; }}
}}

/* ---------- Reduced motion: no animation, no movement ------------------- */
@media (prefers-reduced-motion: reduce) {{
  *, *::before, *::after {{ animation: none !important; }}
  .ss-obj {{ translate: none !important; }}
  .ss-skel i {{ animation: none !important; }}
  [data-testid="stApp"], [class*="st-key-card-"], {_BUTTON}, [class*="st-key-cmp-"] label, .ss-media img, .ss-brand-mark {{ transition: none !important; }}
  [class*="st-key-card-"]:hover, [class*="st-key-card-"]:hover .ss-media img, {_BUTTON}:hover, {_BUTTON}:active,
  .ss-brand:hover .ss-brand-mark {{ transform: none !important; }}
}}
"""


def css(mode: str = "light") -> str:
    """The full stylesheet for ``mode`` ("light" or "dark"): that mode's colour variables plus the shared rules."""
    if mode not in PALETTES:
        mode = "light"
    return f"<style>\n{_variables(mode)}\n{_RULES}\n</style>"


CSS = css("light")

# The brand mark: a flat lens glyph on the accent tile (inline SVG, no image file).
BRAND_MARK = (
    '<span class="ss-brand-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/></svg></span>'
)


def chip(text: str, kind: str = "") -> str:
    """One chip; ``text`` must already be HTML-escaped."""
    cls = f"ss-chip ss-chip-{kind}" if kind else "ss-chip"
    return f'<span class="{cls}">{text}</span>'


def chips(items: list[str]) -> str:
    return f'<div class="ss-chips">{"".join(items)}</div>' if items else ""
