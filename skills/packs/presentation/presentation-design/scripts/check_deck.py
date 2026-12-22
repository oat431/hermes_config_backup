"""Count and measure a .pptx before anybody looks at it.

Usage: python check_deck.py DECK.pptx [--expect N] [--max-words 40]
                            [--min-size 18] [--no-notes]

Per slide: words, smallest text size, notes, shapes outside the slide. The footer
(text that starts below 6.7 inches) is not counted. It cannot see overlaps or text
that runs over: render the slides and look at them.
Exit code 1 when something was found. Needs python-pptx.
"""
import argparse
import sys

from pptx import Presentation
from pptx.util import Inches


def frames(shapes):
    for shape in shapes:
        if shape.shape_type == 6:  # group
            yield from frames(shape.shapes)
        elif getattr(shape, "has_table", False) and shape.has_table:
            for row in shape.table.rows:
                for cell in row.cells:
                    yield shape, cell.text_frame
        elif shape.has_text_frame:
            yield shape, shape.text_frame


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("deck")
    parser.add_argument("--expect", type=int)
    parser.add_argument("--max-words", type=int, default=40)
    parser.add_argument("--min-size", type=float, default=18)
    parser.add_argument("--no-notes", action="store_true", help="notes are not required")
    args = parser.parse_args()

    prs = Presentation(args.deck)
    problems = 0
    for number, slide in enumerate(prs.slides, 1):
        words, sizes, title, found = 0, [], "", []
        for shape, frame in frames(slide.shapes):
            if shape.top is not None and shape.top >= Inches(6.7):
                continue
            text = frame.text.strip()
            title = title or text.split("\n")[0]
            words += len(text.split())
            sizes += [run.font.size.pt for para in frame.paragraphs
                      for run in para.runs if run.font.size and run.text.strip()]
        for shape in slide.shapes:
            if None not in (shape.left, shape.top, shape.width, shape.height) and (
                    shape.left < 0 or shape.top < 0
                    or shape.left + shape.width > prs.slide_width + 10
                    or shape.top + shape.height > prs.slide_height + 10):
                found.append(f"outside the slide: {shape.name}")
        notes = slide.has_notes_slide and slide.notes_slide.notes_text_frame.text.strip()
        if words > args.max_words:
            found.append(f"{words} words")
        if sizes and min(sizes) < args.min_size:
            found.append(f"text of {min(sizes):g} pt")
        if not notes and not args.no_notes:
            found.append("no notes")
        problems += len(found)
        size = f"{min(sizes):g} pt" if sizes else "-"
        print(f"{number:>3}  {words:>3} words  {size:>6}  {title[:60]}"
              + ("   <- " + "; ".join(found) if found else ""))
    total = len(prs.slides)
    if args.expect is not None and total != args.expect:
        problems += 1
        print(f"expected {args.expect} slides, found {total}")
    print(f"{total} slides, {problems} findings. Thai has no spaces: judge its word count by eye.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
