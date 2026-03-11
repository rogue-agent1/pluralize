#!/usr/bin/env python3
"""pluralize - Simple English pluralization. Zero deps."""
import sys,re
RULES=[(r"(x|ch|ss|sh)$","\\1es"),(r"([^aeiouy])y$","\\1ies"),(r"([^f])fe$","\\1ves"),(r"f$","ves"),(r"(o)$","\\1es"),(r"s$","s"),(r"$","s")]
def pluralize(w):
    for p,r in RULES:
        if re.search(p,w,re.I):return re.sub(p,r,w,1,re.I)
    return w+"s"
def main():
    for w in sys.argv[1:]:print(f"{w} → {pluralize(w)}")
if __name__=="__main__":main()
