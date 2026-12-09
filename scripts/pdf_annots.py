#!/usr/bin/env python3
"""Keep PDF comments across LaTeX rebuilds.

latexmk overwrites main.pdf, which deletes comments added in a PDF viewer. scripts/build.sh calls:

  pdf_annots.py save main.pdf      before the build: if main.pdf has comments, copy it to
                                   review/main_annotated_<time>.pdf, write every comment with the text
                                   it marks to review/annotations_<time>.md, and keep them in
                                   review/annotations_latest.json
  pdf_annots.py restore main.pdf   after the build: put the saved comments back into the new main.pdf.
                                   A highlight is re-anchored by searching for the text it marked
                                   (nearest page first); a note by the words around it. Comments whose
                                   text is gone are added as a note on their old page, marked [moved].

Needs PyMuPDF (~/.local/venvs/pdf-annots).
"""
import datetime
import json
import os
import shutil
import sys

import fitz

SKIP = {"Link", "Widget", "Popup"}
MARKUP = {"Highlight", "Underline", "StrikeOut", "Squiggly"}
REVIEW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "review")
LATEST = os.path.join(REVIEW, "annotations_latest.json")


def marked_text(page, annot):
    v = annot.vertices or []
    parts = []
    for i in range(0, len(v) - 3, 4):
        q = fitz.Quad(v[i:i + 4]).rect
        parts.append(page.get_textbox(q + (-0.5, -0.5, 0.5, 0.5)).strip())
    return " ".join(p for p in parts if p)


def near_words(page, rect):
    """Text of the line closest to a note, used to find the same place after a rebuild."""
    c = fitz.Point((rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2)
    words = page.get_text("words")
    if not words:
        return ""
    w0 = min(words, key=lambda w: abs((w[1] + w[3]) / 2 - c.y) * 4 + abs((w[0] + w[2]) / 2 - c.x))
    line = [w for w in words if w[5:7] == w0[5:7]]
    return " ".join(w[4] for w in sorted(line, key=lambda w: w[0]))


def save(pdf):
    doc = fitz.open(pdf)
    out = []
    for page in doc:
        for a in page.annots() or []:
            t = a.type[1]
            if t in SKIP:
                continue
            info = a.info
            out.append(dict(page=page.number, type=t, rect=list(a.rect), content=info.get("content", ""),
                            author=info.get("title", ""), color=(a.colors or {}).get("stroke"),
                            text=marked_text(page, a) if t in MARKUP else "",
                            anchor="" if t in MARKUP else near_words(page, a.rect)))
    if not out:
        print(f"[annots] no comments in {pdf}")
        if os.path.exists(LATEST):
            os.remove(LATEST)  # comments were deleted on purpose: don't bring them back
        return
    os.makedirs(REVIEW, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    shutil.copy2(pdf, os.path.join(REVIEW, f"main_annotated_{ts}.pdf"))
    json.dump(out, open(LATEST, "w"), indent=1)
    with open(os.path.join(REVIEW, f"annotations_{ts}.md"), "w") as f:
        f.write(f"# PDF comments, saved {ts}\n\n")
        for a in out:
            f.write(f"- p. {a['page'] + 1} ({a['type']}{', ' + a['author'] if a['author'] else ''})")
            if a["text"]:
                f.write(f": \"{a['text']}\"")
            if a["content"]:
                f.write(f" — {a['content']}")
            f.write("\n")
    print(f"[annots] saved {len(out)} comments -> review/annotations_{ts}.md, review/main_annotated_{ts}.pdf")


def find(doc, text, page0):
    order = sorted(range(len(doc)), key=lambda p: abs(p - page0))
    for probe in (text, text[:80], text[:40]):
        probe = " ".join(probe.split())
        if len(probe) < 4:
            continue
        for p in order:
            hits = doc[p].search_for(probe, quads=True)
            if hits:
                return p, hits
    return None, None


def restore(pdf):
    if not os.path.exists(LATEST):
        print("[annots] nothing to restore")
        return
    saved = json.load(open(LATEST))
    doc = fitz.open(pdf)
    have = {(p.number, a.info.get("content", "")) for p in doc for a in (p.annots() or [])}
    ok = moved = 0
    for a in saved:
        if (a["page"], a["content"]) in have and a["content"]:
            continue
        key = a["text"] or a["anchor"]
        p, hits = find(doc, key, a["page"]) if key else (None, None)
        found = p is not None
        if not found:
            p = min(a["page"], len(doc) - 1)
        pg = doc[p]  # keep the page alive while its annotation is edited
        if found and a["type"] in MARKUP:
            n = pg.add_highlight_annot(hits) if a["type"] == "Highlight" else \
                pg.add_underline_annot(hits) if a["type"] == "Underline" else \
                pg.add_strikeout_annot(hits) if a["type"] == "StrikeOut" else pg.add_squiggly_annot(hits)
            if a["color"]:
                n.set_colors(stroke=a["color"])
            ok += 1
        elif found:
            r = fitz.Rect(a["rect"])
            n = pg.add_text_annot(fitz.Point(r.x0, hits[0].rect.y0), a["content"])
            ok += 1
        else:
            r = fitz.Rect(a["rect"])
            n = pg.add_text_annot(fitz.Point(r.x0, r.y0), f"[moved] {a['content']}"
                                      + (f"\n(on: \"{a['text']}\")" if a["text"] else ""))
            moved += 1
        n.set_info(content=n.info.get("content") or a["content"], title=a["author"])
        n.update()
    doc.saveIncr() if doc.can_save_incrementally() else doc.save(pdf + ".tmp")
    if os.path.exists(pdf + ".tmp"):
        os.replace(pdf + ".tmp", pdf)
    print(f"[annots] restored {ok} comments at their text, {moved} as [moved] notes")


if __name__ == "__main__":
    {"save": save, "restore": restore}[sys.argv[1]](sys.argv[2] if len(sys.argv) > 2 else "main.pdf")
