"""Visual identity for the Self Search UI: an editorial, product-first look.

Warm ivory canvas, navy-charcoal text, one restrained cobalt accent, white product
surfaces with large uniform imagery, and a serif display face for headings.
No decorative background shapes or ambient animation: the products are the visuals.

One colour = one job:
  cobalt   -> actions, links, focus
  coral    -> problems: failed validation, errors
  mustard  -> caution: synthetic price estimates, fallback answers, "not applied"
  mint     -> verified: requirements met, supported claims, success
  lavender -> quiet accent
  cream    -> ivory canvas; white "paper" for cards and inputs; ink for text

Fonts are the ones Streamlit already bundles and serves locally (OFL):
Source Serif 4 (display), Source Sans 3 (body/controls), Source Code Pro (labels).

Every text/background pair is in ``TEXT_PAIRS`` (WCAG AA 4.5:1) and every
non-text UI pair in ``UI_PAIRS`` (3:1); both are enforced by the test suite.
"""

from __future__ import annotations

from zlib import crc32

PALETTE = {
    "ink": "#1B1F2B",
    "ink_muted": "#545A6B",
    "cream": "#F8F5EF",          # ivory canvas
    "cream_deep": "#F1ECE3",     # image wells, quiet panels
    "paper": "#FFFFFF",
    "line": "#E4DDD2",           # hairline card outlines (not a control boundary)
    "widget_border": "#867E72",  # input/control boundaries (>= 3:1)
    "disabled_bg": "#ECE7DE",
    "cobalt": "#2346D1",
    "cobalt_deep": "#1A35A3",
    "cobalt_tint": "#E9EDFB",
    "coral": "#E8735F",
    "coral_deep": "#AE3426",
    "coral_tint": "#FCE9E5",
    "mustard": "#E3AA2B",
    "mustard_deep": "#6B4B00",
    "mustard_tint": "#FBF0D6",
    "mint": "#6FC9A6",
    "mint_deep": "#0E6544",
    "mint_tint": "#E2F4EC",
    "lavender": "#A99AE6",
    "lavender_deep": "#5A3DB5",
    "lavender_tint": "#EFEBFB",
    "white": "#FFFFFF",
}

# (foreground, background) pairs that carry text -> must be >= 4.5:1.
TEXT_PAIRS = [
    ("ink", "cream"), ("ink", "cream_deep"), ("ink", "paper"), ("ink_muted", "cream"),
    ("ink_muted", "cream_deep"), ("ink_muted", "paper"), ("ink_muted", "disabled_bg"),
    ("white", "ink"), ("white", "cobalt"), ("white", "cobalt_deep"), ("white", "coral_deep"), ("cobalt_deep", "paper"),
    ("cobalt_deep", "cobalt_tint"), ("cobalt", "paper"), ("cobalt", "cream"),
    ("coral_deep", "coral_tint"), ("coral_deep", "paper"),
    ("mustard_deep", "mustard_tint"), ("mustard_deep", "cream"), ("mustard_deep", "paper"),
    ("mint_deep", "mint_tint"), ("mint_deep", "paper"),
    ("lavender_deep", "lavender_tint"), ("lavender_deep", "paper"), ("lavender_deep", "cream_deep"),
    ("ink", "cobalt_tint"), ("ink", "lavender_tint"), ("ink", "mustard_tint"), ("ink", "mint_tint"),
    ("ink", "coral_tint"),
]
# Non-text UI: control boundaries and the focus ring -> must be >= 3:1.
UI_PAIRS = [
    ("widget_border", "paper"), ("widget_border", "cream"), ("widget_border", "cream_deep"),
    ("cobalt_deep", "cream"), ("cobalt_deep", "paper"), ("cobalt_deep", "cream_deep"), ("cobalt", "paper"),
]

# Category -> accent name (small tints only). Fixed for known catalogue categories;
# anything else gets a stable choice from the rest.
CATEGORY_ACCENTS = {"electronics": "cobalt", "sports_and_outdoors": "mint"}
_ACCENT_CYCLE = ("lavender", "mustard", "coral", "cobalt", "mint")


def category_accent(category: str | None) -> str:
    """Accent colour name for a product category (stable, deterministic)."""
    key = (category or "").strip().lower().replace(" ", "_")
    if not key:
        return "cobalt"
    return CATEGORY_ACCENTS.get(key) or _ACCENT_CYCLE[crc32(key.encode()) % len(_ACCENT_CYCLE)]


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


P = PALETTE

_BUTTON = "button[data-testid^='stBaseButton']"
_PRIMARY = "button[data-testid='stBaseButton-primary'], button[data-testid='stBaseButton-primaryFormSubmit']"
_SECONDARY = ("button[data-testid='stBaseButton-secondary'], button[data-testid='stBaseButton-secondaryFormSubmit'], "
              "[data-testid='stDownloadButton'] button")


def _key(prefix: str) -> str:
    """Selector for buttons inside widgets whose key starts with ``prefix`` (Streamlit adds st-key-<key>)."""
    return f"[class*='st-key-{prefix}'] button"


CSS = f"""
<style>
:root {{
  --ss-ink: {P['ink']}; --ss-ink-muted: {P['ink_muted']}; --ss-cream: {P['cream']}; --ss-cream-deep: {P['cream_deep']};
  --ss-paper: {P['paper']}; --ss-line: {P['line']}; --ss-border: {P['widget_border']};
  --ss-cobalt: {P['cobalt']}; --ss-cobalt-deep: {P['cobalt_deep']}; --ss-cobalt-tint: {P['cobalt_tint']};
  --ss-coral: {P['coral']}; --ss-coral-deep: {P['coral_deep']}; --ss-coral-tint: {P['coral_tint']};
  --ss-mustard: {P['mustard']}; --ss-mustard-deep: {P['mustard_deep']}; --ss-mustard-tint: {P['mustard_tint']};
  --ss-mint: {P['mint']}; --ss-mint-deep: {P['mint_deep']}; --ss-mint-tint: {P['mint_tint']};
  --ss-lavender: {P['lavender']}; --ss-lavender-deep: {P['lavender_deep']}; --ss-lavender-tint: {P['lavender_tint']};
  --ss-display: "Source Serif", Georgia, Cambria, "Times New Roman", serif;
  --ss-body: "Source Sans", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --ss-mono: "Source Code Pro", ui-monospace, Consolas, "Liberation Mono", monospace;
  /* Radius by size: tags 4-6, controls 8, cards 12 (inner = outer - padding). */
  --ss-radius-tag: 6px; --ss-radius: 8px; --ss-radius-card: 12px;
  --ss-shadow-sm: 0 1px 2px rgba(27, 31, 43, .05);
  --ss-shadow: 0 1px 2px rgba(27, 31, 43, .05), 0 8px 24px rgba(27, 31, 43, .06);
  /* One easing curve; 150ms for feedback. */
  --ss-ease: cubic-bezier(0.22, 1, 0.36, 1); --ss-fast: 150ms;
}}

/* ---------- Canvas: plain ivory, no decorative layer ---------------------- */
[data-testid="stApp"] {{ background-color: var(--ss-cream); font-family: var(--ss-body); }}
[data-testid="stAppViewContainer"], .stMain, [data-testid="stMainBlockContainer"] {{ background: transparent; }}
/* Streamlit's top bar only holds the developer menu; hidden so it never covers the Self Search header. */
[data-testid="stHeader"] {{ display: none; }}
[data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] {{ background: var(--ss-cream); }}
.block-container {{ max-width: 1240px; padding-top: 24px; padding-bottom: 32px; }}
/* The page is at least one screen tall, so the footer rests at the bottom instead of mid-page. */
[data-testid="stMainBlockContainer"] {{ min-height: 100vh; display: flex; flex-direction: column; }}
[data-testid="stMainBlockContainer"] > div:has(> [data-testid="stVerticalBlock"]) {{ flex: 1 0 auto; display: flex; flex-direction: column; }}
[data-testid="stMainBlockContainer"] > div > [data-testid="stVerticalBlock"] {{ flex: 1 0 auto; }}
[data-testid="stElementContainer"]:has(> div > div > .ss-footer), [data-testid="stElementContainer"]:has(.ss-footer) {{ margin-top: auto; }}

/* ---------- Typography ------------------------------------------------- */
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button {{ font-family: var(--ss-body); }}
.stApp h1, .stApp h2, .stApp h3, .ss-display {{
  font-family: var(--ss-display); font-optical-sizing: auto; font-weight: 500; color: var(--ss-ink);
}}
.stMarkdown p, .stCaption, [data-testid="stCaptionContainer"] {{ line-height: 1.5; }}
/* Streamlit fades captions with opacity .6 (~3:1 on cream); the muted ink alone meets 4.5:1. */
[data-testid="stCaptionContainer"], .stCaption p {{ color: var(--ss-ink-muted); opacity: 1; }}
/* Small labels: sentence case, no tracking, hierarchy from size and colour. */
.ss-label {{ display: block; font-size: 13px; line-height: 20px; font-weight: 500; color: var(--ss-ink-muted);
            margin: 0 0 4px; }}
.ss-section {{ font-size: 14px; line-height: 20px; font-weight: 500; color: var(--ss-ink-muted); margin: 24px 0 8px; }}
.stMarkdown a {{ color: var(--ss-cobalt-deep); text-underline-offset: 3px; }}

/* ---------- Header ------------------------------------------------------- */
.ss-brand {{ font-family: var(--ss-display); font-size: 24px; font-weight: 600; color: var(--ss-ink);
  letter-spacing: -0.01em; line-height: 36px; margin: 0; }}
.ss-brand span {{ color: var(--ss-cobalt); }}
/* Streamlit pulls markdown up by 16px; undo it for the brand so it centres against New search. */
[data-testid="stMarkdownContainer"]:has(> .ss-brand) {{ margin-bottom: 0; }}
.ss-rule {{ height: 1px; background: var(--ss-line); margin: 8px 0 16px; }}

/* ---------- Hero (before the first search) ------------------------------- */
.ss-eyebrow {{ font-size: 15px; line-height: 20px; font-weight: 500; color: var(--ss-cobalt-deep); margin: 48px 0 16px; }}
/* Before the first search the hero sits in the middle of the free space, the footer at the bottom. */
[data-testid="stElementContainer"]:has(.ss-hero-title) {{ margin-top: auto; }}
.ss-hero-title {{ font-family: var(--ss-display); font-size: clamp(40px, 4.4vw, 60px); line-height: 1.06;
  font-weight: 500; color: var(--ss-ink); letter-spacing: -0.02em; max-width: 24ch; margin: 0 0 20px; padding: 0; }}
.ss-hero-sub {{ color: var(--ss-ink-muted); font-size: 18px; line-height: 28px; max-width: 36rem; margin: 0 0 32px; }}

/* ---------- Buttons ---------------------------------------------------- */
{_BUTTON} {{
  border-radius: var(--ss-radius); font-weight: 500; min-height: 40px; height: auto;
  padding: 8px 16px; line-height: 20px; white-space: normal; overflow-wrap: anywhere;
  transition: background-color var(--ss-fast) var(--ss-ease), border-color var(--ss-fast) var(--ss-ease),
              color var(--ss-fast) var(--ss-ease), transform var(--ss-fast) var(--ss-ease);
}}
{_BUTTON}:active {{ transform: scale(.98); }}
{_BUTTON} p {{ white-space: normal; }}
{_PRIMARY} {{ background: var(--ss-ink); border: 1px solid var(--ss-ink); color: #fff; }}
{_PRIMARY.replace(", ", ":hover, ")}:hover {{ background: var(--ss-cobalt-deep); border-color: var(--ss-cobalt-deep); color: #fff; }}
{_SECONDARY} {{ background: var(--ss-paper); border: 1px solid var(--ss-border); color: var(--ss-ink); }}
{_SECONDARY.replace(", ", ":hover, ")}:hover {{ border-color: var(--ss-cobalt-deep); color: var(--ss-cobalt-deep); }}

/* Quiet (text) buttons: cancel, new search */
{_key('cancel-ask')}, {_key('new-search')} {{
  background: transparent; border: 1px solid transparent; color: var(--ss-ink-muted); min-height: 36px;
}}
{_key('cancel-ask')}:hover, {_key('new-search')}:hover {{ background: var(--ss-paper); border-color: var(--ss-line); color: var(--ss-ink); }}
/* Example queries and broaden suggestions: small quiet buttons */
{_key('example-')}, {_key('broaden-')} {{ min-height: 36px; padding: 6px 12px; font-weight: 400; }}
{_key('example-')} {{ background: var(--ss-paper); border: 1px solid var(--ss-line); color: var(--ss-ink); }}
{_key('example-')}:hover {{ border-color: var(--ss-border); color: var(--ss-ink); }}
/* Filter chips are the only pills: radius is half their 32px height */
{_key('chip-')} {{ border-radius: 16px; min-height: 32px; padding: 4px 12px; font-weight: 500;
  background: var(--ss-cobalt-tint); border: 1px solid var(--ss-cobalt-tint); color: var(--ss-cobalt-deep); }}

/* Disabled: muted fill + dashed border, label still readable */
{_BUTTON}:disabled, {_BUTTON}[disabled] {{
  background: var(--ss-disabled, {P['disabled_bg']}) !important; color: var(--ss-ink-muted) !important;
  border: 1px dashed var(--ss-border) !important; cursor: not-allowed; opacity: 1;
}}
/* While a request runs, primary actions look busy */
[data-testid="stApp"][data-test-script-state="running"] {_PRIMARY.split(", ")[0]},
[data-testid="stApp"][data-test-script-state="running"] {_PRIMARY.split(", ")[1]} {{ cursor: progress; opacity: .8; }}

/* ---------- Focus: always visible for keyboard users -------------------- */
.stApp :is(button, a, input, textarea, summary, [role="tab"], [role="checkbox"], [role="switch"], [role="option"]):focus-visible {{
  outline: 3px solid var(--ss-cobalt-deep) !important; outline-offset: 2px !important; box-shadow: none;
}}
/* Checkboxes/toggles visually hide their <input>; ring the visible label instead. */
.stApp label:has(input:focus-visible) {{ outline: 3px solid var(--ss-cobalt-deep); outline-offset: 2px; border-radius: 8px; }}
.stApp :is(.stMain, [data-testid="stTable"], [tabindex]:not(button, a, input, textarea, summary)):focus-visible {{
  outline: 3px solid var(--ss-cobalt-deep) !important; outline-offset: -3px !important;
}}

/* ---------- Inputs ---------------------------------------------------- */
[data-testid="stWidgetLabel"] p {{ font-weight: 500; color: var(--ss-ink); }}
.stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"], .stApp [data-baseweb="select"] > div,
.stApp [data-baseweb="textarea"] {{ background: var(--ss-paper); border-radius: var(--ss-radius); }}
.stApp [data-baseweb="input"], .stApp [data-baseweb="select"] > div {{ border: 1px solid var(--ss-border); }}
.stApp [data-baseweb="input"]:focus-within, .stApp [data-baseweb="select"] > div:focus-within {{
  border-color: var(--ss-cobalt); box-shadow: 0 0 0 3px var(--ss-cobalt-tint);
}}
.stApp input::placeholder, .stApp textarea::placeholder {{ color: var(--ss-ink-muted); opacity: 1; }}
[class*="st-key-hero-query"] input {{ font-size: 18px; min-height: 48px; padding-left: 16px; }}
[class*="st-key-hero-query"] [data-baseweb="input"] {{ border-radius: 10px; box-shadow: var(--ss-shadow-sm); }}
[class*="st-key-hero-search"] {_PRIMARY.split(", ")[1]} {{ min-height: 52px; border-radius: 10px; }}
/* Compare checkbox: same height and radius as the button beside it */
[class*="st-key-cmp-"] label {{ border: 1px solid var(--ss-border); border-radius: var(--ss-radius); padding: 8px 12px;
  background: var(--ss-paper); width: 100%; min-height: 40px; align-items: center; gap: 8px;
  transition: background-color var(--ss-fast) var(--ss-ease), border-color var(--ss-fast) var(--ss-ease); }}
[class*="st-key-cmp-"] label:hover {{ border-color: var(--ss-cobalt-deep); }}
[class*="st-key-cmp-"] label:has(input:checked) {{ background: var(--ss-cobalt-tint); border-color: var(--ss-cobalt); }}
[class*="st-key-cmp-"] label p {{ white-space: normal; overflow: visible; text-overflow: clip; font-weight: 500; }}

/* ---------- Alerts: same colour jobs, plus a left rule ------------------- */
[data-testid="stAlert"] > div {{ border-radius: var(--ss-radius); border-left: 3px solid currentColor; }}
[data-testid="stAlertContentWarning"], [data-testid="stAlertContentError"], [data-testid="stAlertContentInfo"],
[data-testid="stAlertContentSuccess"] {{ font-weight: 400; }}

/* ---------- Filter row, asking bar, answer ------------------------------ */
.ss-filter {{ display: inline-block; padding: 5px 12px; border-radius: 16px; font-size: 14px; line-height: 20px;
  font-weight: 500; background: var(--ss-paper); border: 1px solid var(--ss-line); color: var(--ss-ink); white-space: nowrap; }}
/* Filter chips sit in one compact wrapping row, each only as wide as its label */
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] :is([class*="st-key-chip-"], .ss-filter, [class*="st-key-broaden-"])) {{
  flex-wrap: wrap; gap: 8px !important; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] :is([class*="st-key-chip-"], .ss-filter, [class*="st-key-broaden-"])) > [data-testid="stColumn"] {{
  flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }}
.ss-asking {{ background: var(--ss-cobalt-tint); color: var(--ss-cobalt-deep); border-radius: var(--ss-radius);
  padding: 8px 12px; font-size: 15px; }}
.ss-results-head {{ display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap; margin: 24px 0 8px; }}
.ss-query {{ font-family: var(--ss-display); font-size: clamp(24px, 2.4vw, 32px); line-height: 1.2; font-weight: 500;
  color: var(--ss-ink); letter-spacing: -0.01em; }}
.ss-query::before {{ content: "“"; color: var(--ss-ink-muted); }}
.ss-query::after {{ content: "”"; color: var(--ss-ink-muted); }}
.ss-count {{ color: var(--ss-ink-muted); font-size: 15px; font-variant-numeric: tabular-nums; }}
.ss-summary {{ background: var(--ss-paper); border: 1px solid var(--ss-line); border-left: 3px solid var(--ss-cobalt);
  border-radius: var(--ss-radius); padding: 12px 16px; margin: 8px 0 20px; max-width: 80ch; }}
.ss-summary p {{ margin: 4px 0 0; color: var(--ss-ink); font-size: 16px; line-height: 24px; }}

/* ---------- Chips, tags and badges ------------------------------------- */
.ss-chips {{ display: flex; flex-wrap: wrap; gap: 4px; margin: 4px 0 8px; }}
.ss-chip {{ display: inline-block; padding: 2px 8px; border-radius: var(--ss-radius-tag); font-size: 13px; line-height: 18px;
  font-weight: 500; border: 1px solid var(--ss-line); background: var(--ss-paper); color: var(--ss-ink);
  max-width: 100%; overflow-wrap: anywhere; }}  /* long source feature text wraps instead of overflowing */
.ss-chip-ok {{ background: var(--ss-mint-tint); border-color: var(--ss-mint-tint); color: var(--ss-mint-deep); }}
.ss-chip-warn {{ background: var(--ss-mustard-tint); border-color: var(--ss-mustard-tint); color: var(--ss-mustard-deep); }}
.ss-chip-bad {{ background: var(--ss-coral-tint); border-color: var(--ss-coral-tint); color: var(--ss-coral-deep); }}
.ss-chip-accent, .ss-chip-cobalt {{ background: var(--ss-cobalt-tint); border-color: var(--ss-cobalt-tint); color: var(--ss-cobalt-deep); }}
.ss-chip-mint {{ background: var(--ss-mint-tint); border-color: var(--ss-mint-tint); color: var(--ss-mint-deep); }}
.ss-chip-coral {{ background: var(--ss-coral-tint); border-color: var(--ss-coral-tint); color: var(--ss-coral-deep); }}
.ss-chip-mustard {{ background: var(--ss-mustard-tint); border-color: var(--ss-mustard-tint); color: var(--ss-mustard-deep); }}
.ss-chip-lavender {{ background: var(--ss-lavender-tint); border-color: var(--ss-lavender-tint); color: var(--ss-lavender-deep); }}
/* Claim status: a dot in the status colour, always next to its words */
.ss-claim .ss-chip-ok::before, .ss-claim .ss-chip-warn::before, .ss-claim .ss-chip-bad::before {{
  content: ""; display: inline-block; width: 6px; height: 6px; border-radius: 3px; background: currentColor;
  margin-right: 6px; vertical-align: 2px; }}
/* Quiet note beside a price: converted or source price (a label, not a pill) */
.ss-price-note {{ font-size: 13px; line-height: 20px; color: var(--ss-ink-muted); vertical-align: middle; }}
.ss-badge {{ display: inline-block; font-size: 13px; line-height: 18px; font-weight: 500;
  padding: 2px 8px; border-radius: 4px; background: var(--ss-cobalt-tint); color: var(--ss-cobalt-deep); margin: 0 0 4px; }}
/* Signature: the review ID a claim cites, as a small mono tag (R1, R2...) */
.ss-ref {{ display: inline-block; font-family: var(--ss-mono); font-size: 12px; line-height: 16px; font-weight: 500;
  padding: 1px 5px; border-radius: 4px; border: 1px solid var(--ss-line); background: var(--ss-cream);
  color: var(--ss-ink-muted); font-variant-numeric: tabular-nums; vertical-align: 1px; margin-right: 2px; }}
.ss-cite {{ white-space: nowrap; }}
.ss-cite-none {{ font-size: 13px; color: var(--ss-ink-muted); }}
.ss-review-meta {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-size: 13px; line-height: 20px;
  color: var(--ss-ink-muted); margin: 12px 0 4px; }}

/* ---------- Product cards ---------------------------------------------- */
[class*="st-key-card-"] {{
  background: var(--ss-paper); border: 1px solid var(--ss-line) !important; height: 100%;
  border-radius: var(--ss-radius-card) !important; padding: 12px !important;
  transition: box-shadow var(--ss-fast) var(--ss-ease), border-color var(--ss-fast) var(--ss-ease);
}}
[class*="st-key-card-"]:hover {{ box-shadow: var(--ss-shadow); border-color: #D8CFC1 !important; }}
/* Inner radius = card 12 - padding 12, kept at the 4px floor */
.ss-media {{ border-radius: 4px; overflow: hidden; display: flex; align-items: center; justify-content: center;
  background: var(--ss-cream-deep); aspect-ratio: 1 / 1; width: 100%; padding: 12px; box-sizing: border-box; }}
.ss-media img {{ display: block; width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; }}
.ss-title {{ font-family: var(--ss-body); font-size: 15px; font-weight: 500; line-height: 20px;
  margin: 8px 0 4px; color: var(--ss-ink); display: -webkit-box; -webkit-line-clamp: 2; line-clamp: 2;
  -webkit-box-orient: vertical; overflow: hidden; min-height: 40px; max-height: 40px; overflow-wrap: anywhere; }}
.ss-price {{ display: inline-block; font-size: 20px; line-height: 28px; font-weight: 600; color: var(--ss-ink);
  font-variant-numeric: tabular-nums; margin: 0 8px 0 0; vertical-align: middle; }}
.ss-meta {{ color: var(--ss-ink-muted); font-size: 14px; line-height: 20px; margin: 0; font-variant-numeric: tabular-nums; }}
/* One line of details so every card in a row keeps the same height; the full text is in the title attribute */
.ss-details {{ color: var(--ss-ink-muted); font-size: 14px; line-height: 20px; margin: 0; min-height: 20px;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.ss-claim {{ margin: 4px 0 8px; line-height: 20px; color: var(--ss-ink); font-size: 14px; }}
.ss-claim .ss-chip {{ margin-right: 4px; }}
/* Card grids wrap by available width (tablet), not only below Streamlit's 640px breakpoint */
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-card-"]) {{ flex-wrap: wrap; row-gap: 20px; align-items: stretch; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-card-"]) > [data-testid="stColumn"] {{
  flex: 1 1 15rem !important; min-width: min(15rem, 100%) !important; }}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [class*="st-key-card-"]) > [data-testid="stColumn"]:empty {{ display: none; }}
[data-testid="stColumn"] > [data-testid="stVerticalBlock"]:has(> [data-testid="stLayoutWrapper"] > [class*="st-key-card-"]),
[data-testid="stColumn"] > [data-testid="stVerticalBlock"]:has(> [class*="st-key-card-"]) {{ height: 100%; }}
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-card-"]) {{ height: 100%; }}
/* Button rows inside cards and the example row wrap instead of clipping */
[class*="st-key-card-"] [data-testid="stHorizontalBlock"],
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) {{ flex-wrap: wrap; row-gap: 8px; }}
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) {{ column-gap: 8px !important; }}
[class*="st-key-card-"] [data-testid="stHorizontalBlock"] {{ column-gap: 8px !important; margin-top: auto; }}
[class*="st-key-card-"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {{ flex: 1 1 7.5rem !important; min-width: min(7.5rem, 100%) !important; }}
[data-testid="stHorizontalBlock"]:has([class*="st-key-example-"]) > [data-testid="stColumn"] {{ flex: 0 0 auto !important; width: auto !important; min-width: 0 !important; }}

/* ---------- Loading placeholder grid (only while a request runs) -------- */
.ss-loading {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(14rem, 1fr)); gap: 20px; margin: 16px 0; }}
.ss-skel {{ background: var(--ss-paper); border: 1px solid var(--ss-line); border-radius: var(--ss-radius-card); padding: 12px; }}
.ss-skel i {{ display: block; background: var(--ss-cream-deep); border-radius: 4px; animation: ss-pulse 1.6s var(--ss-ease) infinite; }}
.ss-skel i:first-child {{ aspect-ratio: 1 / 1; margin-bottom: 12px; }}
.ss-skel i + i {{ height: 12px; margin: 8px 0; width: 80%; }}
@keyframes ss-pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .55; }} }}
.ss-progress {{ color: var(--ss-ink-muted); font-size: 15px; }}

/* ---------- Evidence, tabs, expanders, tables -------------------------- */
/* Review quotes read as slips of paper: the evidence behind a claim */
/* Streamlit fades blockquotes to opacity .6, below 4.5:1; quotes are evidence and stay full ink. */
.stApp [data-testid="stMarkdownContainer"] blockquote {{ background: var(--ss-cream); border: 1px solid var(--ss-line);
  border-radius: var(--ss-radius); padding: 8px 12px; margin: 0 0 8px; color: var(--ss-ink); opacity: 1; }}
.stApp [data-testid="stMarkdownContainer"] blockquote p {{ font-size: 15px; line-height: 22px; color: var(--ss-ink); margin: 0; }}
[data-testid="stExpander"] details {{ background: var(--ss-paper); border: 1px solid var(--ss-line); border-radius: var(--ss-radius); }}
[data-testid="stExpander"] summary p {{ font-weight: 500; color: var(--ss-ink); }}
[data-testid="stTable"] {{ overflow-x: auto; max-width: 100%; }}
[data-testid="stTable"] table {{ border-collapse: separate; border-spacing: 0; border: 1px solid var(--ss-line);
  border-radius: var(--ss-radius-card); overflow: hidden; background: var(--ss-paper); font-variant-numeric: tabular-nums; }}
[data-testid="stTable"] thead th {{ background: var(--ss-cream-deep); color: var(--ss-ink); font-weight: 600; }}
[data-testid="stTable"] tbody tr:nth-child(even) td, [data-testid="stTable"] tbody tr:nth-child(even) th {{ background: var(--ss-cream); }}
[data-testid="stTable"] tbody td:first-child, [data-testid="stTable"] tbody th {{ font-weight: 500; color: var(--ss-ink); }}

/* ---------- Chat elements (kept accessible if used) ---------------------- */
[data-testid="stChatMessageAvatarUser"] {{ background-color: var(--ss-coral-deep) !important; color: #fff !important; }}
[data-testid="stChatMessageAvatarAssistant"] {{ background-color: var(--ss-cobalt) !important; color: #fff !important; }}

/* ---------- Footer: one small disclaimer -------------------------------- */
.ss-footer {{ margin-top: 48px; padding-top: 12px; border-top: 1px solid var(--ss-line);
  color: var(--ss-ink-muted); font-size: 13px; line-height: 20px; text-align: center; }}

/* ---------- Small screens --------------------------------------------- */
@media (max-width: 640px) {{
  .block-container {{ padding-left: 16px; padding-right: 16px; }}
  .ss-eyebrow {{ margin-top: 40px; }}
  .ss-hero-title {{ font-size: 36px; }}
  .ss-hero-sub {{ font-size: 16px; line-height: 24px; }}
}}

/* ---------- Reduced motion: no pulsing, no transitions ------------------ */
@media (prefers-reduced-motion: reduce) {{
  .ss-skel i {{ animation: none !important; }}
  [class*="st-key-card-"], {_BUTTON}, [class*="st-key-cmp-"] label {{ transition: none !important; }}
  [class*="st-key-card-"]:hover, {_BUTTON}:hover, {_BUTTON}:active {{ transform: none !important; }}
}}
</style>
"""


def chip(text: str, kind: str = "") -> str:
    """One chip; ``text`` must already be HTML-escaped."""
    cls = f"ss-chip ss-chip-{kind}" if kind else "ss-chip"
    return f'<span class="{cls}">{text}</span>'


def chips(items: list[str]) -> str:
    return f'<div class="ss-chips">{"".join(items)}</div>' if items else ""
