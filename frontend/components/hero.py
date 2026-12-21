"""The Shelf Sense home hero: a large condensed headline with floating "digital objects".

The objects are decorative and drawn entirely in HTML/CSS/inline SVG (no images): fabric
swatch cards fanned out of a slot, a cursor, an "exact matches" toggle, a search-lens tile,
a review-citation tile (R1) and a verified tile, plus a budget filter chip. They stand for
what the product does (describe, filter exactly, cite reviews) and never show a product,
a price, a rating or a review, so nothing on the home screen is invented catalogue data.
All of them are ``aria-hidden``; the headline and subhead carry the meaning.

Motion: each object floats gently on its own loop and drifts with the pointer (parallax,
driven by ``--ss-mx`` / ``--ss-my`` that ``PARALLAX_SCRIPT`` sets). Both stop under
``prefers-reduced-motion``.
"""

from __future__ import annotations

_LENS = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">'
         '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/></svg>')
_CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" '
          'stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>')
_CURSOR = ('<svg viewBox="0 0 32 32"><path d="M6 3l20 11.5-8.6 2.2-4.6 8.3z" fill="currentColor" stroke="#fff" '
           'stroke-width="2.2" stroke-linejoin="round"/></svg>')

HERO_HTML = (
    '<div class="ss-hero">'
    '<div class="ss-deco" aria-hidden="true">'
    # Left: fabric swatches fanned out of a dark slot, with a cursor picking one.
    '<div class="ss-obj ss-fan" style="--depth: 18px; --delay: 0s">'
    '<div class="ss-swatch ss-sw-zari"><span>Zari</span></div>'
    '<div class="ss-swatch ss-sw-cotton"><span>Cotton</span></div>'
    '<div class="ss-swatch ss-sw-emerald"><span>Velvet</span></div>'
    '<div class="ss-swatch ss-sw-silk"><span>Silk</span></div>'
    '<div class="ss-slot"></div>'
    '</div>'
    f'<div class="ss-obj ss-cursor" style="--depth: 30px; --delay: -1.2s">{_CURSOR}</div>'
    '<div class="ss-obj ss-chipf" style="--depth: 24px; --delay: -2.4s"><i></i>Under ₹3,000<b>×</b></div>'
    # Right: the "exact matches" toggle and a cluster of tiles.
    '<div class="ss-obj ss-toggle" style="--depth: 22px; --delay: -0.6s"><i></i></div>'
    f'<div class="ss-obj ss-tile ss-tile-lens" style="--depth: 26px; --delay: -1.8s">{_LENS}</div>'
    '<div class="ss-obj ss-tile ss-tile-ref" style="--depth: 16px; --delay: -3s"><span>R1</span></div>'
    f'<div class="ss-obj ss-tile ss-tile-check" style="--depth: 34px; --delay: -0.9s">{_CHECK}</div>'
    '</div>'
    '<div class="ss-eyebrow">Fashion search, backed by customer reviews</div>'
    '<h1 class="ss-hero-title"><span class="ss-l1">Find the look</span>'
    '<span class="ss-l2">you have</span><span class="ss-l3">in mind</span></h1>'
    '<p class="ss-hero-sub">Sarees, jhumkas, heels and more. Describe it in your own words and see only the '
    "products that match, with the customer reviews behind every claim.</p>"
    "</div>"
)

# Pointer parallax for the hero objects: one listener per page, throttled to animation frames,
# off when the user prefers reduced motion.
PARALLAX_SCRIPT = (
    "<script>if (!window.__ssParallax && !matchMedia('(prefers-reduced-motion: reduce)').matches) {"
    "window.__ssParallax = true; let raf = 0;"
    "document.addEventListener('pointermove', (e) => { if (raf) return; raf = requestAnimationFrame(() => { raf = 0;"
    "const r = document.documentElement.style;"
    "r.setProperty('--ss-mx', ((e.clientX / innerWidth) - .5).toFixed(3));"
    "r.setProperty('--ss-my', ((e.clientY / innerHeight) - .5).toFixed(3)); }); }, {passive: true}); }</script>"
)
