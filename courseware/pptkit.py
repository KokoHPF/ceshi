"""课件版式工具：16:9，暖白底、墨蓝正文、砖红强调、黄色荧光高亮。
行内标记：**加粗**  ==黄色高亮==  !!红色加粗!!  __英文斜体术语__
"""
import re
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

C = dict(bg='F7F4EE', ink='1D2B36', body='33404A', muted='7A8288', red='C0392B', hl='FFE27A',
         teal='1F6F74', teal_l='E3EFEE', red_l='F8E4E0', sand='EDE6DA', line='D9D1C3', navy='15283A', white='FFFFFF')
SANS, SERIF = '微软雅黑', 'Georgia'
W, H = 13.333, 7.5


def rgb(h): return RGBColor.from_string(h)


class Deck:
    def __init__(self, chapter_label, footer):
        self.p = Presentation(); self.p.slide_width = Inches(W); self.p.slide_height = Inches(H)
        self.chapter_label, self.footer, self.n = chapter_label, footer, 0

    # ---------- 基础 ----------
    def new(self, bg=None):
        s = self.p.slides.add_slide(self.p.slide_layouts[6]); self.n += 1
        f = s.background.fill; f.solid(); f.fore_color.rgb = rgb(bg or C['bg'])
        return s

    def rect(self, s, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE, lw=0.75):
        r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        r.shadow.inherit = False
        if fill: r.fill.solid(); r.fill.fore_color.rgb = rgb(fill)
        else: r.fill.background()
        if line: r.line.color.rgb = rgb(line); r.line.width = Pt(lw)
        else: r.line.fill.background()
        if shape == MSO_SHAPE.ROUNDED_RECTANGLE: r.adjustments[0] = 0.06
        self._nostyle(r); return r

    def line(self, s, x1, y1, x2, y2, color, w=1):
        l = s.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        l.line.color.rgb = rgb(color); l.line.width = Pt(w); self._nostyle(l); return l

    @staticmethod
    def _nostyle(sh):
        st = sh._element.find(qn('p:style'))
        if st is not None: sh._element.remove(st)

    def tb(self, s, x, y, w, h, anchor='top', margin=0):
        t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = t.text_frame
        tf.word_wrap = True; tf.auto_size = None
        for side in ('left', 'right', 'top', 'bottom'): setattr(tf, f'margin_{side}', Inches(margin))
        tf.vertical_anchor = {'top': MSO_ANCHOR.TOP, 'middle': MSO_ANCHOR.MIDDLE, 'bottom': MSO_ANCHOR.BOTTOM}[anchor]
        return tf

    def runs(self, para, text, size, color=None, bold=False, font=SANS, italic=False):
        """解析行内标记写入段落"""
        color = color or C['body']
        for tok in re.split(r'(\*\*.+?\*\*|==.+?==|!!.+?!!|__.+?__)', text):
            if not tok: continue
            b, col, hl, it, fn, t = bold, color, False, italic, font, tok
            if tok.startswith('**'): t, b, col = tok[2:-2], True, C['ink']
            elif tok.startswith('=='): t, b, hl, col = tok[2:-2], True, True, C['ink']
            elif tok.startswith('!!'): t, b, col = tok[2:-2], True, C['red']
            elif tok.startswith('__'): t, it, fn, col = tok[2:-2], True, SERIF, C['muted'] if color == C['body'] else color
            r = para.add_run(); r.text = t; f = r.font
            f.size = Pt(size); f.bold = b; f.italic = it; f.color.rgb = rgb(col); f.name = fn
            rPr = r._r.get_or_add_rPr()
            ea = rPr.find(qn('a:ea'))
            if ea is None: ea = etree.SubElement(rPr, qn('a:ea'))
            ea.set('typeface', SANS)
            if hl:
                h = etree.SubElement(rPr, qn('a:highlight')); c = etree.SubElement(h, qn('a:srgbClr')); c.set('val', C['hl'])
                # highlight 必须排在 latin/ea 之前
                rPr.remove(h); rPr.insert(0 if rPr.find(qn('a:solidFill')) is None else list(rPr).index(rPr.find(qn('a:solidFill'))) + 1, h)
        return para

    def para(self, tf, text, size=16, color=None, bold=False, font=SANS, align=None, space_after=6, line=1.25, first=False, italic=False):
        p = tf.paragraphs[0] if first and not tf.paragraphs[0].runs else tf.add_paragraph()
        p.line_spacing = line; p.space_after = Pt(space_after)
        if align: p.alignment = {'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT, 'l': PP_ALIGN.LEFT}[align]
        self.runs(p, text, size, color, bold, font, italic); return p

    # ---------- 页眉页脚 ----------
    def chrome(self, s, tag, title, en=None):
        self.rect(s, 0.6, 0.48, 0.09, 0.42, C['red'])
        tf = self.tb(s, 0.82, 0.42, 9, 0.3)
        self.para(tf, tag, 11.5, C['red'], True, first=True, space_after=0)
        tf = self.tb(s, 0.82, 0.66, 11.6, 0.7)
        p = self.para(tf, title, 28, C['ink'], True, first=True, space_after=0, line=1.0)
        if en: self.runs(p, '   ' + en, 14, C['muted'], False, SERIF, True)
        self.line(s, 0.6, 1.42, W - 0.6, 1.42, C['line'], 0.75)
        self.foot(s)

    def foot(self, s, dark=False):
        col = 'A9B4BC' if dark else C['muted']
        tf = self.tb(s, 0.6, H - 0.42, 9, 0.25)
        self.para(tf, self.footer, 9, col, first=True, space_after=0)
        tf = self.tb(s, W - 1.6, H - 0.42, 1.0, 0.25)
        self.para(tf, f'{self.n:02d}', 10, col, True, SERIF, 'r', first=True, space_after=0)

    # ---------- 内容块 ----------
    def items(self, s, x, y, w, h, items, size=15.5):
        """竖向排布内容项，返回底部 y。项：
        ('p', 文本) 段落 | ('b', 文本) 圆点 | ('h', 文本) 小标题 | ('step', n, 文本) 步骤
        ('tip', 标题, 文本) 青色提示框 | ('warn', 标题, 文本) 红色警示框 | ('gap', 英寸)"""
        cy = y
        for it in items:
            k = it[0]
            if k == 'gap': cy += it[1]; continue
            if k == 'h':
                tf = self.tb(s, x, cy, w, 0.4); self.para(tf, it[1], size + 1.5, C['teal'], True, first=True, space_after=0)
                cy += 0.46; continue
            if k in ('p', 'b'):
                lines = self._lines(it[1], w - (0.28 if k == 'b' else 0), size); hh = lines * size * 1.32 / 72 + 0.08
                if k == 'b':
                    self.rect(s, x + 0.04, cy + size * 0.55 / 72, 0.09, 0.09, C['red'], shape=MSO_SHAPE.OVAL)
                    tf = self.tb(s, x + 0.28, cy, w - 0.28, hh)
                else: tf = self.tb(s, x, cy, w, hh)
                self.para(tf, it[1], size, first=True, space_after=0, line=1.2); cy += hh + 0.1; continue
            if k == 'step':
                lines = self._lines(it[2], w - 0.55, size); hh = max(0.42, lines * size * 1.32 / 72 + 0.08)
                c = self.rect(s, x, cy + 0.02, 0.36, 0.36, C['ink'], shape=MSO_SHAPE.OVAL)
                tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                self.para(tf, str(it[1]), 12, C['white'], True, SERIF, 'c', first=True, space_after=0, line=1.0)
                tf = self.tb(s, x + 0.55, cy, w - 0.55, hh); self.para(tf, it[2], size, first=True, space_after=0, line=1.2)
                cy += hh + 0.12; continue
            if k in ('tip', 'warn'):
                fill, acc = (C['teal_l'], C['teal']) if k == 'tip' else (C['red_l'], C['red'])
                lines = self._lines(it[2], w - 0.5, size - 1); hh = lines * (size - 1) * 1.32 / 72 + 0.62
                self.rect(s, x, cy, w, hh, fill); self.rect(s, x, cy, 0.07, hh, acc)
                tf = self.tb(s, x + 0.25, cy + 0.12, w - 0.4, hh - 0.2)
                self.para(tf, it[1], size - 0.5, acc, True, first=True, space_after=3)
                self.para(tf, it[2], size - 1, space_after=0, line=1.2)
                cy += hh + 0.16; continue
        return cy

    @staticmethod
    def _lines(text, w, size):
        t = re.sub(r'\*\*|==|!!|__', '', text)
        units = sum(1 if ord(ch) > 0x2E80 else 0.55 for ch in t)
        per = max(1, w * 72 / size * 0.97)
        return max(1, -(-units // per))

    def figs(self, s, x, y, w, h, figs, cols=None, cap_size=10.5):
        """figs: [(路径, 图注)]，等高一行或网格，按比例最大化放入框内，保持原始像素不重采样"""
        n = len(figs); cols = cols or n; rows = -(-n // cols); gap = 0.22; caph = 0.42
        ims = [Image.open(p) for p, _ in figs]
        best = None
        for hh in [h / rows - caph - gap * (rows - 1) / rows - i * 0.02 for i in range(400)]:
            if hh <= 0.3: break
            ok = True; rowsw = []
            for r in range(rows):
                ws = [im.width / im.height * hh for im in ims[r * cols:(r + 1) * cols]]
                tw = sum(ws) + gap * (len(ws) - 1); rowsw.append(tw)
                if tw > w: ok = False
            if ok: best = (hh, rowsw); break
        hh, rowsw = best
        tot = rows * (hh + caph) + gap * (rows - 1); cy = y + (h - tot) / 2
        for r in range(rows):
            cx = x + (w - rowsw[r]) / 2
            for i in range(r * cols, min(n, (r + 1) * cols)):
                ww = ims[i].width / ims[i].height * hh
                s.shapes.add_picture(figs[i][0], Inches(cx), Inches(cy), Inches(ww), Inches(hh))
                tf = self.tb(s, cx, cy + hh + 0.06, max(ww, 1.6), caph)
                self.para(tf, figs[i][1], cap_size, C['muted'], first=True, space_after=0, line=1.1)
                cx += ww + gap
            cy += hh + caph + gap

    # ---------- 页型 ----------
    def divider(self, num, title, en, bullets):
        s = self.new(C['navy'])
        tf = self.tb(s, 0.9, 1.2, 4, 2.2)
        self.para(tf, num, 120, C['red'], True, SERIF, first=True, space_after=0, line=0.9)
        tf = self.tb(s, 0.95, 3.45, 8, 1.0)
        self.para(tf, title, 40, C['white'], True, first=True, space_after=4, line=1.0)
        self.para(tf, en, 16, 'A9B4BC', False, SERIF, italic=True)
        self.line(s, 0.95, 4.75, 4.2, 4.75, C['red'], 2)
        tf = self.tb(s, 0.95, 4.95, 7.5, 2)
        for i, b in enumerate(bullets):
            self.para(tf, f'—  {b}', 15, 'D5DCE1', first=(i == 0), space_after=6)
        self.foot(s, True)
        return s

    def save(self, path): self.p.save(path)
