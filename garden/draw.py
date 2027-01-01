"""Adds a visitor's petal to the garden and draws it again. Only the GitHub login is ever used."""
import json, os, random, re
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
FONT = json.loads((HERE / "glyphs.json").read_text())
PETAL = "M0 1C-.62 .55 -.86 -.1 -.58 -.62C-.45 -.88 -.2 -1 -.1 -.98L0 -.74L.1 -.98C.2 -1 .45 -.88 .58 -.62C.86 -.1 .62 .55 0 1Z"
THEMES = {
    "dark": dict(bg="#21131a", ink="#fbeee6", mute="#c9a7a3", petals=["#ffd3da", "#ffb3c0", "#f58ba0", "#e8637d"]),
    "light": dict(bg="#f1e2d5", ink="#2a1216", mute="#7c5553", petals=["#f7a9b8", "#f2879d", "#e4607c", "#cf3f60"]),
}


def text(words, x, y, size, fill, middle=False):
    k, at, out = size / FONT["em"], 0, []
    for c in words:
        width, path = FONT["g"][c]
        out.append(f'<path transform="translate({at:.1f} 0) scale({k:.4f} {-k:.4f})" d="{path}"/>')
        at += width * k
    return f'<g fill="{fill}" transform="translate({x - (at / 2 if middle else 0):.1f} {y})">{"".join(out)}</g>'


def draw(people, theme, phone):
    t = THEMES[theme]
    width, columns, show = (640, 3, 9) if phone else (1280, 6, 12)
    pad, row, top = (40, 126, 112) if phone else (64, 126, 112)
    last = people[-show:][::-1]
    rows = max(1, -(-len(last) // columns))
    height = top + rows * row + 14
    n = len(people)
    title = "Nobody has dropped a petal yet. Be the first!" if not n else f"{n} {'petal' if n == 1 else 'petals'} so far. Drop yours!"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="t"><title id="t">{title}</title>'
           '<style>.p{animation:s 6s ease-in-out infinite alternate}@keyframes s{from{transform:translateY(-5px) rotate(-9deg)}to{transform:translateY(4px) rotate(11deg)}}@media(prefers-reduced-motion:reduce){.p{animation:none}}</style>'
           f'<rect width="{width}" height="{height}" rx="24" fill="{t["bg"]}"/>']
    out.append(text(title, pad, 60, 27 if phone else 30, t["ink"]))
    step = (width - 2 * pad) / columns
    if not last:
        out.append(f'<g transform="translate({width / 2} {top + 62})"><g class="p"><path d="{PETAL}" transform="scale(34)" fill="none" stroke="{t["petals"][1]}" stroke-width=".06" stroke-dasharray=".2 .14"/></g></g>')
    for i, who in enumerate(last):
        rng = random.Random(who["login"])
        x, y = pad + step * (i % columns + .5), top + row * (i // columns) + 40
        name = who["login"] if len(who["login"]) <= 13 else who["login"][:12] + "."
        out.append(f'<g transform="translate({x:.0f} {y})"><g class="p" style="animation-delay:{-rng.random() * 12:.1f}s"><path d="{PETAL}" transform="rotate({rng.randrange(360)}) scale({rng.uniform(24, 31):.1f})" fill="{rng.choice(t["petals"])}"/></g></g>')
        out.append(text(name, x, y + 61, 23, t["mute"], middle=True))
    (HERE / f"garden-{theme}{'-phone' if phone else ''}.svg").write_text("".join(out) + "</svg>")


def main():
    store = HERE / "petals.json"
    people = json.loads(store.read_text())
    login = os.environ.get("VISITOR", "")
    if login:
        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", login):
            raise SystemExit("not a person's login")
        if login.lower() not in (p["login"].lower() for p in people):
            people.append({"login": login, "date": date.today().isoformat()})
            store.write_text(json.dumps(people, indent=1) + "\n")
    for theme in THEMES:
        for phone in (False, True):
            draw(people, theme, phone)


if __name__ == "__main__":
    main()
