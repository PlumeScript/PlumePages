"""Check that a compiled pages document contains no flow-only (block)
element nested inside a phrasing element (span, a, em, strong, ...).

Usage: python tests/check_inline.py <file.html> [...]
Prints diagnostics, then VALIDE / INVALIDE: <reason> as the last line.
"""
import sys
from html.parser import HTMLParser

# Flow-only elements: valid as flow content, NOT valid as phrasing content.
FLOW_ONLY = {
    "div", "p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li",
    "table", "section", "article", "header", "footer", "nav", "aside",
    "main", "blockquote", "form", "fieldset", "details", "dialog",
    "figure", "address", "canvas", "pre", "dl", "dd", "dt",
}
# Phrasing containers: an element of these tags must not contain flow-only
# elements. (hr/br are phrasing themselves, not containers.)
PHRASING_CONTAINERS = {
    "span", "a", "b", "i", "em", "strong", "small", "mark", "sub", "sup",
    "code", "q", "s", "u", "cite", "dfn", "abbr", "time", "data", "var",
    "kbd", "samp", "label", "button", "output", "progress", "meter",
    "script", "noscript", "del", "ins", "bdi", "bdo", "ruby", "rt", "rp",
}


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.violations = []

    def handle_starttag(self, tag, attrs):
        self.stack.append(tag)
        if tag in FLOW_ONLY:
            for anc in reversed(self.stack[:-1]):
                if anc in PHRASING_CONTAINERS:
                    self.violations.append(
                        f"<{tag}> nested in <{anc}> (line {self.getpos()[0]})")
                    break

    def handle_startendtag(self, tag, attrs):
        if tag in FLOW_ONLY:
            for anc in reversed(self.stack):
                if anc in PHRASING_CONTAINERS:
                    self.violations.append(
                        f"<{tag}/> nested in <{anc}> (line {self.getpos()[0]})")
                    break

    def handle_endtag(self, tag):
        # pop to the matching open tag (tolerate the void/escaped quirks)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i] == tag:
                del self.stack[i:]
                return


def check(path):
    tree = Tree()
    with open(path, encoding="utf-8") as f:
        tree.feed(f.read())
    # flow markers must be spans with the class, not divs
    return tree.violations


def main():
    if len(sys.argv) < 2:
        print("INVALIDE: no file given")
        return 1
    ok = True
    for path in sys.argv[1:]:
        v = check(path)
        if v:
            ok = False
            print(f"[{path}] {len(v)} violation(s):")
            for x in v[:20]:
                print("  -", x)
        else:
            print(f"[{path}] no flow-only element inside a phrasing element")
    print("VALIDE" if ok else "INVALIDE: block element nested in phrasing element")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
