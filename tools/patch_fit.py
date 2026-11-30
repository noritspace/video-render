#!/usr/bin/env python3
"""Fit-to-width patch for Frontline Atlas style hyperframes projects.

The template renders big stat headlines with `.stat .big{font-size:150px;
white-space:nowrap}` and no fitting logic, so any stat line longer than the
1080px frame is clipped at both edges (e.g. "Radar early warning").

This patch makes each `.big` shrink to fit a 960px safe width. It is
idempotent: running it twice does nothing the second time.

Usage: python3 patch_fit.py <project-dir>   (dir containing index.html)
       python3 patch_fit.py <project-dir>/index.html
"""
import sys
import os

HELPER = (
    "function fitBig(w){const b=w.querySelector('.big');if(!b)return;"
    "b.style.display='inline-block';b.style.fontSize='150px';"
    "const cw=b.getBoundingClientRect().width;"
    "if(cw>960){b.style.fontSize=Math.floor(150*960/cw)+'px';}}\n"
)

MARK = "function stat(t,d,big,sub,y,at){"
CALL_FROM = "{top:(y||560)+'px'});"
CALL_TO = "{top:(y||560)+'px'});fitBig(w);"


def patch(path):
    p = path
    if os.path.isdir(p):
        p = os.path.join(p, "index.html")
    s = open(p, encoding="utf-8").read()
    if "fitBig" in s:
        return p, 0
    if MARK not in s:
        raise SystemExit("stat() not found in %s - template changed?" % p)
    s = s.replace(MARK, HELPER + MARK, 1)
    n = s.count(CALL_FROM)
    s = s.replace(CALL_FROM, CALL_TO)
    open(p, "w", encoding="utf-8").write(s)
    return p, n


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path, n = patch(sys.argv[1])
    print("patched %s (%d call sites)" % (path, n))
