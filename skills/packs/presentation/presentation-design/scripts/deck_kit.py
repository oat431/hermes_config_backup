"""Building blocks for python-pptx decks: 16:9, positions in inches.

    from deck_kit import Deck
    deck = Deck(palette={"bg": "FFFFFF", "text": "222222", "primary": "1F5FA8"})
    s = deck.slide("A statement as the title", notes="What to say")
    deck.points(s, ["First", "Second"])
    deck.save("out.pptx")

Palette keys: bg, text, primary, surface, border, on_primary, muted.
Missing keys are filled in, so read all of them from the brand file if there is one.
"""
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

W, H = 13.333, 7.5
LEFT, WIDTH, TOP = 0.667, 12.0, 1.7


class Deck:
    def __init__(self, palette, font="Calibri", mono="Consolas", footer=""):
        base = {"bg": "FFFFFF", "text": "222222", "primary": "1F5FA8"}
        base.update(palette)
        base.setdefault("surface", base["bg"])
        base.setdefault("border", base["text"])
        base.setdefault("on_primary", "000000")
        base.setdefault("muted", base["text"])
        self.color = {k: v.lstrip("#").upper() for k, v in base.items()}
        self.font, self.mono, self.footer = font, mono, footer
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Inches(W), Inches(H)
        self._numbered = []

    # --- basics -----------------------------------------------------------
    def rgb(self, name):
        return RGBColor.from_string(self.color.get(name, name.lstrip("#")).upper())

    def box(self, slide, x, y, w, h, fill="surface", line=None, shape="RECTANGLE"):
        item = slide.shapes.add_shape(
            getattr(MSO_SHAPE, shape), Inches(x), Inches(y), Inches(w), Inches(h))
        item.shadow.inherit = False
        item.fill.solid()
        item.fill.fore_color.rgb = self.rgb(fill)
        if line:
            item.line.color.rgb = self.rgb(line)
            item.line.width = Pt(1)
        else:
            item.line.fill.background()
        return item

    def text(self, slide, x, y, w, h, lines, size=24, color="text", bold=False,
             align="LEFT", anchor="TOP", mono=False, gap=6):
        """lines: a string, or a list. Each item is one paragraph."""
        frame = slide.shapes.add_textbox(
            Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
        self._fill(frame, lines, size, color, bold, align, anchor, mono, gap)
        return frame

    def _fill(self, frame, lines, size, color, bold, align, anchor, mono, gap):
        frame.word_wrap = True
        frame.vertical_anchor = getattr(MSO_ANCHOR, anchor)
        frame.margin_left = frame.margin_right = 0
        frame.margin_top = frame.margin_bottom = 0
        for index, line in enumerate([lines] if isinstance(lines, str) else lines):
            para = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
            para.alignment = getattr(PP_ALIGN, align)
            para.space_after = Pt(gap)
            run = para.add_run()
            run.text = line
            run.font.size, run.font.bold = Pt(size), bold
            run.font.color.rgb = self.rgb(color)
            self._face(run, self.mono if mono else self.font)

    @staticmethod
    def _face(run, name):
        """Set the Latin font and the complex-script font that Thai uses."""
        run.font.name = name
        props = run._r.get_or_add_rPr()
        for tag in ("a:cs",):
            node = props.find(qn(tag))
            if node is None:
                node = props.makeelement(qn(tag), {})
                props.find(qn("a:latin")).addnext(node)
            node.set("typeface", name)

    # --- slides -----------------------------------------------------------
    def slide(self, title=None, notes="", bg="bg", numbered=True):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = self.rgb(bg)
        if title:
            self.text(slide, LEFT, 0.5, WIDTH, 0.95, title, 34, "primary", True, anchor="MIDDLE")
        if notes:
            slide.notes_slide.notes_text_frame.text = notes
        if numbered:
            self._numbered.append((len(self.prs.slides), slide))
        return slide

    def cover(self, title, subtitle="", byline="", notes=""):
        slide = self.slide(notes=notes, numbered=False)
        self.text(slide, LEFT, 2.6, WIDTH, 1.6, title, 54, "primary", True, anchor="BOTTOM")
        if subtitle:
            self.text(slide, LEFT, 4.4, WIDTH, 0.7, subtitle, 28)
        if byline:
            self.text(slide, LEFT, 6.5, WIDTH, 0.4, byline, 18, "muted")
        return slide

    def section(self, number, title, purpose="", notes=""):
        slide = self.slide(notes=notes, numbered=False)
        self.text(slide, LEFT, 2.1, WIDTH, 0.7, number, 28, "muted", mono=True)
        self.text(slide, LEFT, 2.8, WIDTH, 1.2, title, 44, "primary", True)
        if purpose:
            self.text(slide, LEFT, 4.2, WIDTH, 0.7, purpose, 24)
        return slide

    # --- components -------------------------------------------------------
    def points(self, slide, items, y=TOP, size=24):
        step = 0.85
        for index, item in enumerate(items):
            top = y + index * step
            self.box(slide, LEFT, top + 0.14, 0.12, 0.12, "primary")
            self.text(slide, LEFT + 0.4, top, WIDTH - 0.4, step, item, size)

    def columns(self, slide, cards, y=TOP, h=3.9, size=20):
        """cards: [(heading, [lines]), ...], two to four."""
        gap = 0.35
        width = (WIDTH - gap * (len(cards) - 1)) / len(cards)
        for index, (heading, lines) in enumerate(cards):
            x = LEFT + index * (width + gap)
            self.box(slide, x, y, width, h, "surface", "border")
            self.box(slide, x, y, 0.07, h, "primary")
            self.text(slide, x + 0.3, y + 0.25, width - 0.5, 0.5, heading, size + 2, "primary", True)
            self.text(slide, x + 0.3, y + 0.95, width - 0.5, h - 1.1, lines, size)

    def steps(self, slide, items, y=2.3, size=18):
        """items: [(name, description), ...], three to six."""
        width = WIDTH / len(items)
        self.box(slide, LEFT + width / 2, y + 0.33, WIDTH - width, 0.03, "border")
        for index, (name, what) in enumerate(items):
            x = LEFT + index * width
            badge = self.box(slide, x + width / 2 - 0.35, y, 0.7, 0.7, "primary", shape="OVAL")
            self._fill(badge.text_frame, str(index + 1), 20, "on_primary", True,
                       "CENTER", "MIDDLE", True, 0)
            self.text(slide, x + 0.1, y + 0.95, width - 0.2, 0.5, name, size + 2,
                      "primary", True, "CENTER")
            self.text(slide, x + 0.1, y + 1.55, width - 0.2, 1.9, what, size, align="CENTER")

    def table(self, slide, rows, widths=None, y=TOP, row_h=0.6, size=18):
        """rows: the first one is the header."""
        cols = len(rows[0])
        widths = widths or [WIDTH / cols] * cols
        grid = slide.shapes.add_table(
            len(rows), cols, Inches(LEFT), Inches(y), Inches(sum(widths)),
            Inches(row_h * len(rows))).table
        for col, width in enumerate(widths):
            grid.columns[col].width = Inches(width)
        for r, row in enumerate(rows):
            grid.rows[r].height = Inches(row_h)
            for c, value in enumerate(row):
                cell = grid.cell(r, c)
                cell.fill.solid()
                cell.fill.fore_color.rgb = self.rgb("primary" if r == 0 else "surface")
                self._fill(cell.text_frame, str(value), size,
                           "on_primary" if r == 0 else "text", r == 0, "LEFT", "MIDDLE", False, 0)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.margin_left = cell.margin_right = Inches(0.15)
        return grid

    def big_number(self, slide, number, meaning, source=""):
        self.text(slide, LEFT, 2.0, WIDTH, 1.7, number, 96, "primary", True, mono=True)
        self.text(slide, LEFT, 4.0, WIDTH, 1.0, meaning, 28)
        if source:
            self.text(slide, LEFT, 6.2, WIDTH, 0.4, "Source: " + source, 18, "muted")

    def code(self, slide, source, y=TOP, h=4.2, size=20):
        self.box(slide, LEFT, y, WIDTH, h, "surface", "border")
        self.text(slide, LEFT + 0.35, y + 0.3, WIDTH - 0.7, h - 0.6,
                  source.rstrip("\n").split("\n"), size, mono=True, gap=0)

    def banner(self, slide, line, y=6.0, size=22):
        strip = self.box(slide, LEFT, y, WIDTH, 0.65, "primary")
        self._fill(strip.text_frame, line, size, "on_primary", True, "CENTER", "MIDDLE", False, 0)

    def picture(self, slide, path, y=TOP, h=4.8):
        """Place an image, centred and in proportion, inside the content area."""
        image = slide.shapes.add_picture(path, Inches(LEFT), Inches(y), height=Inches(h))
        if image.width > Inches(WIDTH):
            image.height = int(image.height * Inches(WIDTH) / image.width)
            image.width = Inches(WIDTH)
        image.left = int((Inches(W) - image.width) / 2)
        return image

    def save(self, path):
        total = len(self.prs.slides)
        for number, slide in self._numbered:
            if self.footer:
                self.text(slide, LEFT, 6.95, 9, 0.3, self.footer, 12, "muted")
            self.text(slide, 10.667, 6.95, 2, 0.3, f"{number:02d} / {total:02d}", 12,
                      "muted", align="RIGHT", mono=True)
        self._numbered = []
        self.prs.save(path)
        return path
