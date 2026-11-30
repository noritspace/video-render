#!/usr/bin/env python3
"""Caption spacing patch for Frontline Atlas style hyperframes projects.

Problem: caption words are `.cap span.w{...display:inline-block;margin:0 10px}`
inside a flex container, so the gap between words is the margin only. The
karaoke effect animates the active word with `scale:1.1`, which grows the word
box by 10% each side and eats that margin. Where two highlighted words sit next
to each other (or one long word is highlighted) the space closes completely and
the words read as one: "thebloodiestday", "ofNapoleon'sempire.".

Fix: make the emphasis grow vertically only (`scaleY`) so it never changes the
word's width, and give the words a little more air (margin 14px). Colour change
is unchanged, so the karaoke look survives.

Idempotent: running it twice does nothing the second time.

Usage: python3 patch_caps.py <project-dir>   (dir containing index.html)
       python3 patch_caps.py <project-dir>/index.html
"""
import sys
import os

OLD_CSS = ".cap span.w{color:rgba(255,255,255,.6);display:inline-block;margin:0 10px}"
NEW_CSS = ".cap span.w{color:rgba(255,255,255,.6);display:inline-block;margin:0 14px}"

OLD_ON = "{color:'#f0b84a',scale:1.1,duration:.1}"
NEW_ON = "{color:'#f0b84a',scaleY:1.12,duration:.1}"

OLD_OFF = "{color:'#ffffff',scale:1,duration:.12}"
NEW_OFF = "{color:'#ffffff',scaleY:1,duration:.12}"

MARK = "scaleY:1.12"


def patch(path):
    p = path
    if os.path.isdir(p):
        p = os.path.join(p, "index.html")
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        return p, 0, 0
    n_css = s.count(OLD_CSS)
    n_on = s.count(OLD_ON)
    n_off = s.count(OLD_OFF)
    if n_on == 0 and n_off == 0:
        raise SystemExit("caption karaoke not found in %s - template changed?" % p)
    s = s.replace(OLD_CSS, NEW_CSS)
    s = s.replace(OLD_ON, NEW_ON)
    s = s.replace(OLD_OFF, NEW_OFF)
    open(p, "w", encoding="utf-8").write(s)
    return p, n_css, n_on + n_off


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path, css, anim = patch(sys.argv[1])
    print("patched %s (css %d, anim %d)" % (path, css, anim))
