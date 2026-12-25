"""KokoPilot × Cat-ear Hakua fancy dark-glassmorphism widgets (pure Tk + Pillow)."""
import math
import os
import tkinter as tk
import tkinter.font as tkfont
from PIL import Image, ImageDraw, ImageTk

# KokoPilot × Cat-ear Hakua Midnight Indigo + Warm Gold + Sakura Pink palette
BG = "#0e1020"
CARD = "#161a30"
CARD_2 = "#1e2340"
BORDER = "#2c3154"
BORDER_HI = "#4c4a78"
RAISED = "#23284a"
HOVER = "#2e345e"
TEXT = "#f8fafc"
MUTED = "#a8b0cc"
DIM = "#6d7596"
ACCENT = "#f5d758"
ACCENT_HOVER = "#ffe67a"
ACCENT_SOFT = "#2a2417"
ACCENT_BORDER = "#7a6328"
ACCENT_INK = "#14110a"
SAKURA = "#f472b6"
CYAN = "#38bdf8"
LIVE = "#4ade80"
LIVE_BG = "#122923"
LIVE_BORDER = "#225e48"
IDLE = "#7c84a6"
WARN = "#f5d758"
VIEWPORT_BG = "#090b18"


def ui_font(size, weight="normal", display=False, mono=False):
    fams = set(tkfont.families())
    if mono:
        for fam in ("Cascadia Mono", "Consolas", "Segoe UI"):
            if fam in fams:
                return (fam, size, weight)
    prefs = (("Segoe UI Variable Display", "Segoe UI")
             if display else ("Segoe UI Variable Text", "Segoe UI"))
    for fam in prefs:
        if fam in fams:
            return (fam, size, weight)
    return ("Segoe UI", size, weight)


def dpi_scale(widget):
    try:
        return max(1.0, float(widget.winfo_fpixels("1i")) / 96.0)
    except tk.TclError:
        return 1.0


def _hex_rgba(color, alpha=255):
    c = color.lstrip("#")
    return int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), alpha


def _render_pill(w, h, radius, fill, bg, outline=None, outline_w=1, sheen=False):
    """3x supersampled antialiased rounded rectangle composited onto bg."""
    w, h = max(2, int(w)), max(2, int(h))
    ss = 3
    W, H = w * ss, h * ss
    r = min(int(radius * ss), min(W, H) // 2)
    img = Image.new("RGBA", (W, H), _hex_rgba(bg, 255))
    draw = ImageDraw.Draw(img)
    pad = max(1, ss // 2)
    box = [pad, pad, W - 1 - pad, H - 1 - pad]
    draw.rounded_rectangle(box, radius=r, fill=_hex_rgba(fill, 255))
    if sheen and h >= 18:
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.rounded_rectangle(
            [pad + ss, pad + ss, W - 1 - pad - ss, pad + max(ss * 2, H // 3)],
            radius=max(1, r - ss),
            fill=(255, 255, 255, 14),
        )
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rounded_rectangle(box, radius=r, fill=255)
        img = Image.composite(Image.alpha_composite(img, overlay), img, mask)
        draw = ImageDraw.Draw(img)
    if outline:
        draw.rounded_rectangle(box, radius=r, outline=_hex_rgba(outline, 255), width=max(1, round(outline_w * ss)))
    return img.convert("RGB").resize((w, h), Image.LANCZOS)


def sleepy_lid(t):
    """How far the lids are down (0 open .. 1 shut) `t` seconds into dozing off, then jerking awake."""
    t %= 4.4
    ease = lambda x: x * x * (3. - 2. * x)
    if t < 2.7:
        return .48 + .52 * ease(t / 2.7)
    if t < 3.4:
        return 1.
    if t < 3.6:
        return 1. - .68 * ease((t - 3.4) / .2)
    return .32 + .16 * ease((t - 3.6) / .8)


def render_eyes(w, h, look=(0., 0.), awake=True, bg=VIEWPORT_BG, lid=0.):
    """Cat-ear Hakua amber-gold gaze eyes looking toward `look` (-1..1 on each axis).

    Includes fluffy cat ears with sakura inner ears, amber irises, starlight catchlights,
    soft sakura cheeks, and sleepy eyelids (`lid`: 0 open .. 1 shut).
    """
    ss = 3
    W, H = w * ss, h * ss
    img = Image.new("RGBA", (W, H), _hex_rgba(bg, 255))
    bd = ImageDraw.Draw(img)

    # Subtle starlight sparkles in the night-sky viewport
    for sx, sy, sr, col in (
        (W * 0.12, H * 0.22, 3.2 * ss, "#fde68a"),
        (W * 0.88, H * 0.20, 3.0 * ss, "#f9a8d4"),
        (W * 0.84, H * 0.78, 2.2 * ss, "#7dd3fc"),
        (W * 0.16, H * 0.76, 2.2 * ss, "#c084fc"),
    ):
        bd.polygon([
            (sx, sy - sr), (sx + sr * 0.35, sy - sr * 0.35),
            (sx + sr, sy), (sx + sr * 0.35, sy + sr * 0.35),
            (sx, sy + sr), (sx - sr * 0.35, sy + sr * 0.35),
            (sx - sr, sy), (sx - sr * 0.35, sy - sr * 0.35),
        ], fill=_hex_rgba(col, 190))

    r = H * 0.27
    cy = H * 0.56
    ry = r if awake else r * 0.44
    length = max(1., math.hypot(*look))

    # Cute cat ears perched above each eye
    for side in (-1, 1):
        cx = W / 2 + side * r * 1.15
        outer_ear = [
            (cx - side * r * 0.72, cy - r * 0.78),
            (cx + side * r * 0.18, cy - r * 1.88),
            (cx + side * r * 0.86, cy - r * 0.62),
        ]
        inner_ear = [
            (cx - side * r * 0.46, cy - r * 0.84),
            (cx + side * r * 0.16, cy - r * 1.56),
            (cx + side * r * 0.58, cy - r * 0.74),
        ]
        bd.polygon(outer_ear, fill=_hex_rgba("#f1f5f9", 240), outline=_hex_rgba(ACCENT, 220))
        bd.polygon(inner_ear, fill=_hex_rgba(SAKURA, 185))

        # Soft sakura blush cheek beneath outer corner of eye
        bx, by = cx + side * r * 0.65, cy + r * 0.88
        bd.ellipse((bx - r * 0.42, by - r * 0.18, bx + r * 0.42, by + r * 0.18), fill=_hex_rgba(SAKURA, 72))

    # Tiny cat mouth ":3" centered below eyes
    mx, my = W / 2, cy + r * 0.96
    mw = r * 0.22
    bd.arc((mx - mw * 2, my - mw, mx, my + mw), 15, 165, fill=_hex_rgba("#f9a8d4", 200), width=max(1, round(r * 0.06)))
    bd.arc((mx, my - mw, mx + mw * 2, my + mw), 15, 165, fill=_hex_rgba("#f9a8d4", 200), width=max(1, round(r * 0.06)))

    base_rgb = img.convert("RGB")
    for side in (-1, 1):
        cx = W / 2 + side * r * 1.15
        eye = Image.new("L", (W, H), 0)
        ImageDraw.Draw(eye).ellipse((cx - r, cy - ry, cx + r, cy + ry), fill=255)
        face = Image.new("RGB", (W, H), "#fffaf5")
        d = ImageDraw.Draw(face)
        px, py = cx + look[0] / length * r * 0.42, cy + look[1] / length * r * 0.42
        # Warm amber-gold iris ring + deep pupil
        d.ellipse((px - r * 0.58, py - r * 0.58, px + r * 0.58, py + r * 0.58), fill="#f59e0b")
        d.ellipse((px - r * 0.46, py - r * 0.46, px + r * 0.46, py + r * 0.46), fill="#fde047")
        d.ellipse((px - r * 0.30, py - r * 0.30, px + r * 0.30, py + r * 0.30), fill="#1b142c")
        # Twin anime catchlights
        hx, hy = px - r * 0.18, py - r * 0.20
        d.ellipse((hx - r * 0.15, hy - r * 0.15, hx + r * 0.15, hy + r * 0.15), fill="#ffffff")
        hx2, hy2 = px + r * 0.16, py + r * 0.18
        d.ellipse((hx2 - r * 0.07, hy2 - r * 0.07, hx2 + r * 0.07, hy2 + r * 0.07), fill="#fef3c7")
        if lid > 0.:
            edge = cy - ry + 2 * ry * min(1., lid)
            d.rectangle((cx - r, cy - ry, cx + r, edge), fill="#262040")
            d.line((cx - r, edge, cx + r, edge), fill=ACCENT, width=max(1, round(r * 0.08)))
        base_rgb.paste(face, (0, 0), eye)
        ImageDraw.Draw(base_rgb).ellipse((cx - r, cy - ry, cx + r, cy + ry), outline=ACCENT, width=max(1, round(r * 0.08)))
    return base_rgb.resize((w, h), Image.LANCZOS)


class Card(tk.Frame):
    """Hairline-bordered dark matte card."""
    def __init__(self, parent, bg=CARD, border=BORDER, padx=14, pady=12, **kw):
        super().__init__(
            parent, bg=bg, padx=padx, pady=pady,
            highlightthickness=1, highlightbackground=border, highlightcolor=border, **kw,
        )


class ToggleSwitch(tk.Canvas):
    """Antialiased warm-yellow pill toggle switch."""
    def __init__(self, parent, value=False, command=None, bg=CARD):
        s = dpi_scale(parent)
        self._bw = round(42 * s)
        self._bh = round(23 * s)
        self._bg = bg
        self._on = bool(value)
        self._hover = False
        self._command = command
        self._photo = None
        super().__init__(
            parent, width=self._bw, height=self._bh, bg=bg,
            highlightthickness=0, bd=0, cursor="hand2",
        )
        self.bind("<Enter>", self._enter)
        self.bind("<Leave>", self._leave)
        self.bind("<ButtonRelease-1>", self._click)
        self._draw()

    def get(self):
        return self._on

    def set(self, value, silent=True):
        self._on = bool(value)
        self._draw()
        if not silent and self._command:
            self._command()

    def _enter(self, _):
        self._hover = True
        self._draw()

    def _leave(self, _):
        self._hover = False
        self._draw()

    def _click(self, ev):
        if 0 <= ev.x < self._bw and 0 <= ev.y < self._bh:
            self._on = not self._on
            self._draw()
            if self._command:
                self._command()

    def _draw(self):
        w, h = self._bw, self._bh
        ss = 3
        W, H = w * ss, h * ss
        img = Image.new("RGBA", (W, H), _hex_rgba(self._bg, 255))
        draw = ImageDraw.Draw(img)
        if self._on:
            track = ACCENT_HOVER if self._hover else ACCENT
            border = "#ffea8f" if self._hover else "#f5d758"
            thumb = "#ffffff"
        else:
            track = "#34343c" if self._hover else "#2a2a30"
            border = "#4a4a55" if self._hover else "#3a3a42"
            thumb = "#d4d4dc" if self._hover else "#9e9ea8"
        pad = ss
        draw.rounded_rectangle([pad, pad, W - 1 - pad, H - 1 - pad], radius=H // 2,
                               fill=_hex_rgba(track), outline=_hex_rgba(border), width=ss)
        m = round(3.0 * ss)
        d = H - 2 * m
        tx = (W - m - d) if self._on else m
        draw.ellipse([tx, m + ss // 2, tx + d, m + d + ss // 2], fill=(0, 0, 0, 60))
        draw.ellipse([tx, m, tx + d, m + d], fill=_hex_rgba(thumb))
        self._photo = ImageTk.PhotoImage(img.convert("RGB").resize((w, h), Image.LANCZOS))
        self.delete("all")
        self.create_image(0, 0, anchor="nw", image=self._photo)


class WarmSlider(tk.Canvas):
    """Smooth antialiased warm-yellow slider (for pointer speed)."""
    def __init__(self, parent, value=1.0, min_val=0.5, max_val=2.0, step=0.1, command=None, bg=CARD, width=150):
        s = dpi_scale(parent)
        self._scale = s
        self._bw = round(width * s)
        self._bh = round(24 * s)
        self._bg = bg
        self._min = float(min_val)
        self._max = float(max_val)
        self._step = float(step)
        self._val = float(value)
        self._command = command
        self._hover = False
        self._drag = False
        self._photo = None
        super().__init__(
            parent, width=self._bw, height=self._bh, bg=bg,
            highlightthickness=0, bd=0, cursor="hand2",
        )
        self.bind("<Enter>", lambda _: self._set_hover(True))
        self.bind("<Leave>", lambda _: self._set_hover(False))
        self.bind("<ButtonPress-1>", self._press)
        self.bind("<B1-Motion>", self._move)
        self.bind("<ButtonRelease-1>", self._release)
        self._draw()

    def _set_hover(self, on):
        self._hover = on
        self._draw()

    def set(self, val):
        self._val = max(self._min, min(self._max, float(val)))
        self._draw()

    def _update_from_x(self, x):
        pad = round(9 * self._scale)
        span = max(1, self._bw - 2 * pad)
        frac = max(0.0, min(1.0, (x - pad) / span))
        raw = self._min + frac * (self._max - self._min)
        snapped = round(round(raw / self._step) * self._step, 2)
        snapped = max(self._min, min(self._max, snapped))
        if snapped != self._val:
            self._val = snapped
            self._draw()
            if self._command:
                self._command(self._val)

    def _press(self, ev):
        self._drag = True
        self._update_from_x(ev.x)

    def _move(self, ev):
        if self._drag:
            self._update_from_x(ev.x)

    def _release(self, _):
        self._drag = False
        self._draw()

    def _draw(self):
        w, h = self._bw, self._bh
        ss = 3
        W, H = w * ss, h * ss
        img = Image.new("RGBA", (W, H), _hex_rgba(self._bg, 255))
        draw = ImageDraw.Draw(img)
        pad = round(9 * self._scale * ss)
        cy = H // 2
        th = max(2, round(2.5 * self._scale * ss))
        frac = (self._val - self._min) / max(1e-6, self._max - self._min)
        kx = round(pad + frac * (W - 2 * pad))
        # Track background
        draw.rounded_rectangle([pad, cy - th, W - pad, cy + th], radius=th, fill=_hex_rgba("#32323a"))
        # Active warm-yellow track
        if kx > pad + th:
            draw.rounded_rectangle([pad, cy - th, kx, cy + th], radius=th, fill=_hex_rgba(ACCENT))
        # Knob
        kr = round((7.2 if (self._hover or self._drag) else 6.4) * self._scale * ss)
        draw.ellipse([kx - kr, cy - kr + ss, kx + kr, cy + kr + ss], fill=(0, 0, 0, 70))
        draw.ellipse([kx - kr, cy - kr, kx + kr, cy + kr],
                     fill=_hex_rgba(ACCENT_HOVER if self._drag else ACCENT),
                     outline=_hex_rgba("#fff4b8"), width=ss)
        self._photo = ImageTk.PhotoImage(img.convert("RGB").resize((w, h), Image.LANCZOS))
        self.delete("all")
        self.create_image(0, 0, anchor="nw", image=self._photo)


def _draw_gear(img, cx, cy, outer_r, color, hole_fill):
    """Draw a crisp 8-tooth mechanical gear icon onto an RGBA supersampled image."""
    d = ImageDraw.Draw(img)
    col = _hex_rgba(color, 255)
    teeth = 8
    r_root = outer_r * 0.72
    r_tip = outer_r
    r_hole = outer_r * 0.34
    half_base = math.pi / teeth * 0.44
    half_tip = math.pi / teeth * 0.30
    pts = []
    for i in range(teeth):
        a = (2 * math.pi * i) / teeth
        pts.append((cx + r_root * math.cos(a - half_base), cy + r_root * math.sin(a - half_base)))
        pts.append((cx + r_tip * math.cos(a - half_tip), cy + r_tip * math.sin(a - half_tip)))
        pts.append((cx + r_tip * math.cos(a + half_tip), cy + r_tip * math.sin(a + half_tip)))
        pts.append((cx + r_root * math.cos(a + half_base), cy + r_root * math.sin(a + half_base)))
    d.polygon(pts, fill=col)
    d.ellipse([cx - r_root * 1.03, cy - r_root * 1.03, cx + r_root * 1.03, cy + r_root * 1.03], fill=col)
    d.ellipse([cx - r_hole, cy - r_hole, cx + r_hole, cy + r_hole], fill=_hex_rgba(hole_fill, 255))


class PillButton(tk.Canvas):
    """Crisp antialiased rounded button/pill that auto-fits its text at any DPI."""
    def __init__(
        self, parent, text, command, *,
        variant="secondary", primary=False, selected=None, disabled=False,
        bg=None, padx=12, pady=6, radius=9, font=None, expand=False,
        keycap=None, icon=None,
    ):
        self._parent_bg = bg if bg is not None else parent.cget("bg")
        self._scale = dpi_scale(parent)
        self._text = text
        self._icon = icon
        self._keycap = keycap
        self._command = command
        self._padx = round(padx * self._scale)
        self._pady = round(pady * self._scale)
        self._radius = round(radius * self._scale)
        self._expand = expand
        self._hover = False
        self._pressed = False
        self._disabled = bool(disabled)
        self._primary = bool(primary)
        self._selected = selected
        self._variant = "primary" if primary else variant
        self._font = font or ui_font(10 if primary else 9, "bold" if primary else "normal")
        self._font_obj = tkfont.Font(font=self._font)
        self._kc_font = ui_font(8, "bold", mono=True)
        self._kc_font_obj = tkfont.Font(font=self._kc_font)
        self._photo = None
        w, h = self._measure()
        super().__init__(
            parent, width=w, height=h, bg=self._parent_bg,
            highlightthickness=0, bd=0, cursor="arrow" if self._disabled else "hand2",
        )
        self._cur_w, self._cur_h = w, h
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
        if expand:
            self.bind("<Configure>", self._on_configure)
        self._draw()

    def _measure(self):
        if self._icon and not self._text:
            sz = round(34 * self._scale)
            return sz, sz
        tw = self._font_obj.measure(self._text)
        th = self._font_obj.metrics("linespace")
        extra = 0
        if self._keycap:
            extra = self._kc_font_obj.measure(self._keycap) + round(22 * self._scale)
        return max(round(28 * self._scale), tw + extra + 2 * self._padx), max(round(24 * self._scale), th + 2 * self._pady)

    def _palette(self):
        if self._disabled:
            return (CARD_2, CARD_2, BORDER, DIM, False)
        v = self._variant
        if v == "primary" or self._primary:
            return (ACCENT, ACCENT_HOVER, "#ffea8f", ACCENT_INK, True)
        if v == "pause_cta":
            return (CARD_2, HOVER, BORDER_HI, TEXT, True)
        if v == "keycap":
            if self._selected:
                return (ACCENT_SOFT, "#352e16", ACCENT, ACCENT, False)
            return ("#19191d", "#24242a", BORDER_HI, TEXT, True)
        if v == "segment":
            if self._selected:
                return ("#32323a", "#3b3b44", "#4b4b56", TEXT, True)
            return (self._parent_bg, "#28282e", None, MUTED, False)
        if v == "ghost":
            if self._selected:
                return (ACCENT_SOFT, "#352e16", ACCENT_BORDER, ACCENT, False)
            return (self._parent_bg, RAISED, None, MUTED, False)
        if self._selected is True:
            return (ACCENT_SOFT, "#352e16", ACCENT_BORDER, ACCENT, True)
        if self._selected is False:
            return (CARD_2, RAISED, BORDER, MUTED, False)
        return (RAISED, HOVER, BORDER_HI, TEXT, True)

    def style(self, primary=False, selected=None, disabled=False, variant=None, keycap=...):
        self._disabled = bool(disabled)
        self._primary = bool(primary)
        if selected is not None:
            self._selected = selected
        elif primary:
            self._selected = None
        if variant is not None:
            self._variant = variant
        elif primary:
            self._variant = "primary"
        if keycap is not ...:
            self._keycap = keycap
        self.configure(cursor="arrow" if self._disabled else "hand2")
        self._draw()

    def set_text(self, text, keycap=...):
        changed = text != self._text or (keycap is not ... and keycap != self._keycap)
        if not changed:
            return
        self._text = text
        if keycap is not ...:
            self._keycap = keycap
        w, h = self._measure()
        if not self._expand:
            self._cur_w, self._cur_h = w, h
            super().configure(width=w, height=h)
        else:
            self._cur_h = h
            super().configure(height=h)
        self._draw()

    def configure(self, cnf=None, **kw):
        text = kw.pop("text", None)
        if kw or cnf:
            super().configure(cnf, **kw)
        if text is not None:
            self.set_text(text)

    config = configure

    def _on_configure(self, ev):
        if ev.width > 4 and ev.width != self._cur_w:
            self._cur_w = ev.width
            self._draw()

    def _on_enter(self, _):
        if not self._disabled:
            self._hover = True
            self._draw()

    def _on_leave(self, _):
        self._hover = False
        self._pressed = False
        self._draw()

    def _on_press(self, _):
        if not self._disabled:
            self._pressed = True
            self._draw()

    def _on_release(self, ev):
        was_pressed = self._pressed
        self._pressed = False
        self._draw()
        if (was_pressed and not self._disabled and self._command
                and 0 <= ev.x < self._cur_w and 0 <= ev.y < self._cur_h):
            self._command()

    def _draw(self):
        w, h = max(4, self._cur_w), max(4, self._cur_h)
        fill, hover_fill, border, fg, sheen = self._palette()
        bg_fill = hover_fill if (self._hover and not self._disabled) else fill
        dy = 1 if self._pressed else 0
        if self._icon == "gear":
            ss = 3
            W, H = w * ss, h * ss
            r = min(int(self._radius * ss), min(W, H) // 2)
            base = Image.new("RGBA", (W, H), _hex_rgba(self._parent_bg, 255))
            d = ImageDraw.Draw(base)
            pad = max(1, ss // 2)
            box = [pad, pad, W - 1 - pad, H - 1 - pad]
            d.rounded_rectangle(box, radius=r, fill=_hex_rgba(bg_fill, 255))
            if border:
                d.rounded_rectangle(box, radius=r, outline=_hex_rgba(border, 255), width=ss)
            _draw_gear(base, W / 2, H / 2 + dy * ss, min(W, H) * 0.27, fg, bg_fill)
            self._photo = ImageTk.PhotoImage(base.convert("RGB").resize((w, h), Image.LANCZOS))
            self.delete("all")
            self.create_image(0, 0, anchor="nw", image=self._photo)
            return
        if bg_fill == self._parent_bg and border is None:
            self.delete("all")
            self._photo = None
        else:
            img = _render_pill(w, h, self._radius, bg_fill, self._parent_bg,
                               outline=border, outline_w=1, sheen=sheen)
            self._photo = ImageTk.PhotoImage(img)
            self.delete("all")
            self.create_image(0, 0, anchor="nw", image=self._photo)
        if self._keycap and not self._disabled:
            s = self._scale
            tw = self._font_obj.measure(self._text)
            kw = self._kc_font_obj.measure(self._keycap) + round(12 * s)
            kh = self._kc_font_obj.metrics("linespace") + round(4 * s)
            gap = round(10 * s)
            total = tw + gap + kw
            x0 = (w - total) / 2
            self.create_text(x0, h / 2 + dy, text=self._text, fill=fg, font=self._font, anchor="w")
            kx = x0 + tw + gap
            ky = (h - kh) / 2 + dy
            kc_outline = "#3a3316" if self._primary else "#4a4a55"
            kc_fg = ACCENT_INK if self._primary else MUTED
            self.create_rectangle(kx, ky, kx + kw, ky + kh, outline=kc_outline, width=1)
            self.create_text(kx + kw / 2, h / 2 + dy, text=self._keycap, fill=kc_fg, font=self._kc_font, anchor="center")
        else:
            self.create_text(w / 2, h / 2 + dy, text=self._text, fill=fg, font=self._font, anchor="center")


class LiveDot(tk.Canvas):
    """Crisp antialiased glowing status indicator dot (green/gray/yellow)."""
    def __init__(self, parent, color=WARN, bg=BG):
        s = dpi_scale(parent)
        self._bw = round(14 * s)
        self._bh = round(14 * s)
        self._bg = bg
        self._color = color
        self._photo = None
        super().__init__(parent, width=self._bw, height=self._bh, bg=bg, highlightthickness=0, bd=0)
        self._draw()

    def set_color(self, color):
        if color != self._color:
            self._color = color
            self._draw()

    def _draw(self):
        w, h = self._bw, self._bh
        ss = 3
        W, H = w * ss, h * ss
        img = Image.new("RGBA", (W, H), _hex_rgba(self._bg, 255))
        d = ImageDraw.Draw(img)
        cx, cy = W // 2, H // 2
        r_glow = round(W * 0.44)
        r_dot = round(W * 0.30)
        d.ellipse([cx - r_glow, cy - r_glow, cx + r_glow, cy + r_glow], fill=_hex_rgba(self._color, 55))
        d.ellipse([cx - r_dot, cy - r_dot, cx + r_dot, cy + r_dot], fill=_hex_rgba(self._color, 255))
        self._photo = ImageTk.PhotoImage(img.convert("RGB").resize((w, h), Image.LANCZOS))
        self.delete("all")
        self.create_image(0, 0, anchor="nw", image=self._photo)


def make_app_icon(size=64):
    """KokoPilot cat-ear Hakua emblem: silver-white cat ears + amber-gold eyes on midnight indigo."""
    ss = 3
    S = size * ss
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pad = round(2 * ss)
    d.rounded_rectangle([pad, pad + round(6 * ss), S - 1 - pad, S - 1 - pad], radius=round(16 * ss),
                        fill=_hex_rgba("#12152a"), outline=_hex_rgba(ACCENT, 200), width=round(2 * ss))
    # Fluffy cat ears on top of the badge
    d.polygon([(round(S * 0.14), round(S * 0.28)), (round(S * 0.22), round(S * 0.04)), (round(S * 0.42), round(S * 0.20))],
              fill=_hex_rgba("#f8fafc"), outline=_hex_rgba(ACCENT, 230))
    d.polygon([(round(S * 0.19), round(S * 0.24)), (round(S * 0.24), round(S * 0.10)), (round(S * 0.36), round(S * 0.20))],
              fill=_hex_rgba(SAKURA, 210))
    d.polygon([(round(S * 0.86), round(S * 0.28)), (round(S * 0.78), round(S * 0.04)), (round(S * 0.58), round(S * 0.20))],
              fill=_hex_rgba("#f8fafc"), outline=_hex_rgba(ACCENT, 230))
    d.polygon([(round(S * 0.81), round(S * 0.24)), (round(S * 0.76), round(S * 0.10)), (round(S * 0.64), round(S * 0.20))],
              fill=_hex_rgba(SAKURA, 210))
    cy = round(S * 0.58)
    rx = round(10.5 * ss)
    ry = round(12 * ss)
    for cx in (round(S * 0.34), round(S * 0.66)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=_hex_rgba(ACCENT, 255))
        px = cx + round(2.5 * ss)
        pr = round(5.0 * ss)
        d.ellipse([px - pr, cy - pr, px + pr, cy + pr], fill=_hex_rgba("#1b142c", 255))
        hr = round(1.8 * ss)
        d.ellipse([px - hr - round(1.5 * ss), cy - hr - round(2 * ss),
                   px + hr - round(1.5 * ss), cy + hr - round(2 * ss)], fill=(255, 255, 255, 235))
    return ImageTk.PhotoImage(img.resize((size, size), Image.LANCZOS))


def make_hakua_avatar(size=38, bg=BG):
    """Circular Cat-ear Hakua portrait badge cropped from assets/hakua-cat-ears.jpg."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "hakua-cat-ears.jpg")
    if not os.path.isfile(path):
        return None
    try:
        src = Image.open(path).convert("RGBA")
        sw, sh = src.size
        # Focus on Hakua's face & cat ears (center-left of the 16:9 showcase)
        side = min(sw, sh)
        left = max(0, int((sw - side) * 0.28))
        top = 0
        cropped = src.crop((left, top, left + side, top + side))
        ss = 3
        S = size * ss
        cropped = cropped.resize((S, S), Image.LANCZOS)
        mask = Image.new("L", (S, S), 0)
        pad = round(2 * ss)
        ImageDraw.Draw(mask).ellipse([pad, pad, S - 1 - pad, S - 1 - pad], fill=255)
        canvas = Image.new("RGBA", (S, S), _hex_rgba(bg, 255))
        canvas.paste(cropped, (0, 0), mask)
        d = ImageDraw.Draw(canvas)
        d.ellipse([pad, pad, S - 1 - pad, S - 1 - pad], outline=_hex_rgba(ACCENT, 240), width=round(2.2 * ss))
        return ImageTk.PhotoImage(canvas.convert("RGB").resize((size, size), Image.LANCZOS))
    except Exception:
        return None
