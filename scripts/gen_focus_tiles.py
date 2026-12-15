#!/usr/bin/env python3
"""Generate the animated pixel-art "Current Focus" tiles in assets/focus/.

Each tile is a 32x32 pixel grid scaled to 192x192, animated with CSS only
(GitHub renders README SVGs as <img>, so no JS or hover; CSS animation works).
Run:  python3 scripts/gen_focus_tiles.py
"""
from pathlib import Path

GRID, S = 32, 6
OUT = Path(__file__).resolve().parent.parent / "assets" / "focus"

BG, BORDER = "#0d1117", "#30363d"
GREY, LIGHT, DARK, MID = "#8b949e", "#c9d1d9", "#161b22", "#484f58"
RED, YELLOW, GREEN, CYAN, BLUE = "#f85149", "#d29922", "#3fb950", "#22d3ee", "#58a6ff"
CLAUDE, WHITE, CORAL = "#d97757", "#e6edf3", "#ff7043"

FONT = {
    "A": "010101111101101", "C": "011100100100011", "D": "110101101101110",
    "E": "111100110100111", "G": "011100101101011", "I": "111010010010111",
    "L": "100100100100111", "O": "010101101101010", "P": "110101110100100",
    "R": "110101110101101", "S": "011100010001110", "U": "101101101101011",
    "V": "101101101101010", "2": "110001010100111", " ": "000000000000000",
}

CSS = """
.blink{animation:blink 1s steps(1,end) infinite}
.eyes{animation:eyes 3.5s steps(1,end) infinite}
.bob{animation:bob 1s steps(1,end) infinite}
.wa{animation:wa .8s steps(1,end) infinite}
.wb{animation:wb .8s steps(1,end) infinite}
.pkt{animation:flow 1.3s steps(13,end) infinite}
.wifi{animation:wifi 1.2s steps(1,end) infinite}
.pulse{animation:pulse 1.6s steps(1,end) infinite}
.s1{animation:s1 3s steps(1,end) infinite}
.s2{animation:s2 3s steps(1,end) infinite}
.s3{animation:s3 3s steps(1,end) infinite}
.spA{animation:wa 1.6s steps(1,end) infinite}
.spB{animation:wb 1.6s steps(1,end) infinite}
.dot{animation:dot 1.2s steps(1,end) infinite}
@keyframes blink{50%{opacity:0}}
@keyframes eyes{0%{opacity:1}90%{opacity:0}95%{opacity:1}}
@keyframes bob{50%{transform:translateY(-6px)}}
@keyframes wa{50%{opacity:0}}
@keyframes wb{0%{opacity:0}50%{opacity:1}}
@keyframes flow{from{transform:translateX(0)}to{transform:translateX(78px)}}
@keyframes wifi{0%{opacity:1}40%{opacity:.15}}
@keyframes pulse{50%{opacity:.35}}
@keyframes s1{0%{opacity:0}15%{opacity:1}90%{opacity:0}}
@keyframes s2{0%{opacity:0}40%{opacity:1}90%{opacity:0}}
@keyframes s3{0%{opacity:0}65%{opacity:1}90%{opacity:0}}
@keyframes dot{0%{opacity:.25}33%{opacity:1}66%{opacity:.25}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def r(x, y, w, h, c):
    return f'<rect x="{x*S}" y="{y*S}" width="{w*S}" height="{h*S}" fill="{c}"/>'


def g(cls, *rects, style=""):
    st = f' style="{style}"' if style else ""
    return f'<g class="{cls}"{st}>' + "".join(rects) + "</g>"


def frame():
    return "".join([
        r(1, 0, 30, 32, BORDER), r(0, 1, 32, 30, BORDER),
        r(2, 1, 28, 30, BG), r(1, 2, 30, 28, BG),
    ])


def label(text, color, y=26):
    w = 4 * len(text) - 1
    x0 = (GRID - w) // 2
    out = []
    for i, ch in enumerate(text):
        bits = FONT[ch]
        for row in range(5):
            for col in range(3):
                if bits[row * 3 + col] == "1":
                    out.append(r(x0 + i * 4 + col, y + row, 1, 1, color))
    return "".join(out)


def svg(title, body):
    size = GRID * S
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}" shape-rendering="crispEdges" role="img" '
        f'aria-label="{title}"><title>{title}</title><style>{CSS}</style>'
        f"{frame()}{body}</svg>\n"
    )


def ros2():
    robot = g("bob",
        r(15, 3, 2, 3, GREY),                      # antenna stem
        r(9, 6, 14, 9, GREY), r(10, 7, 12, 7, DARK),  # head + face
        r(8, 9, 1, 3, GREY), r(23, 9, 1, 3, GREY),     # ears
        r(14, 12, 4, 1, CYAN),                      # mouth
        r(14, 15, 4, 1, MID),                       # neck
        r(8, 16, 16, 6, GREY), r(10, 17, 12, 4, LIGHT),  # body + chest panel
        r(14, 18, 2, 2, YELLOW), r(17, 18, 4, 1, MID), r(17, 20, 4, 1, MID),
        r(5, 16, 3, 2, GREY), r(5, 18, 2, 3, GREY),  # left arm
        g("blink", r(15, 1, 2, 2, RED)),           # antenna light
        g("eyes", r(12, 9, 2, 2, CYAN), r(18, 9, 2, 2, CYAN)),
        g("blink", r(11, 18, 2, 2, GREEN), style="animation-delay:-.5s"),
        g("wa", r(24, 16, 3, 2, GREY), r(25, 18, 2, 3, GREY)),  # arm down
        g("wb", r(24, 16, 3, 2, GREY), r(25, 12, 2, 4, GREY)),  # arm up (wave)
    )
    wheels = r(9, 22, 5, 2, MID) + r(18, 22, 5, 2, MID) + r(11, 22, 1, 1, LIGHT) + r(20, 22, 1, 1, LIGHT)
    return svg("ROS 2 robotics", wheels + robot + label("ROS 2", BLUE))


def edge():
    board, pcb = "#1a7f37", "#116329"
    parts = [
        r(3, 10, 16, 12, board), r(3, 21, 16, 1, pcb),   # ESP32 board
        r(4, 11, 4, 1, YELLOW), r(7, 11, 1, 2, YELLOW), r(4, 12, 1, 1, YELLOW),  # PCB antenna
        r(9, 13, 6, 6, DARK),                              # SoC
        *[r(x, 12, 1, 1, GREY) for x in (10, 12, 14)],
        *[r(x, 19, 1, 1, GREY) for x in (10, 12, 14)],
        r(8, 14, 1, 1, GREY), r(8, 16, 1, 1, GREY),
        r(15, 14, 1, 1, GREY), r(15, 17, 1, 1, GREY),
        r(16, 16, 2, 1, YELLOW),                           # trace
        r(18, 14, 2, 4, GREY),                             # USB port
        r(20, 13, 9, 6, WHITE), r(20, 18, 9, 1, LIGHT),    # Coral USB stick
        g("pulse", r(24, 14, 2, 2, CORAL)),                # TPU busy
        g("blink", r(5, 17, 2, 2, RED)),                   # status LED
        g("wifi", r(5, 8, 3, 1, CYAN)),
        g("wifi", r(4, 7, 1, 1, CYAN), r(5, 6, 3, 1, CYAN), r(8, 7, 1, 1, CYAN), style="animation-delay:.3s"),
        g("wifi", r(3, 5, 1, 2, CYAN), r(4, 4, 5, 1, CYAN), r(9, 5, 1, 2, CYAN), style="animation-delay:.6s"),
    ]
    parts += [g("pkt", r(15, 16, 1, 1, CYAN), style=f"animation-delay:-{d}s") for d in (0, .43, .87)]
    return svg("Embedded and edge AI", "".join(parts) + label("EDGE AI", GREEN))


def devops():
    parts = [
        r(3, 3, 26, 20, MID), r(4, 4, 24, 3, BORDER), r(4, 7, 24, 15, "#010409"),
        r(5, 5, 1, 1, RED), r(7, 5, 1, 1, YELLOW), r(9, 5, 1, 1, GREEN),
        r(6, 9, 1, 1, GREEN), r(7, 10, 1, 1, GREEN), r(6, 11, 1, 1, GREEN),  # > prompt
        r(9, 10, 10, 1, GREY),                                              # command
        r(6, 14, 4, 3, BORDER), r(14, 14, 4, 3, BORDER), r(22, 14, 4, 3, BORDER),
        r(10, 15, 4, 1, MID), r(18, 15, 4, 1, MID),
        g("s1", r(6, 14, 4, 3, GREEN), r(10, 15, 4, 1, GREEN)),            # build
        g("s2", r(14, 14, 4, 3, GREEN), r(18, 15, 4, 1, GREEN)),           # test
        g("s3", r(22, 14, 4, 3, GREEN)),                                    # ship
        r(6, 19, 1, 1, GREEN), r(7, 20, 1, 1, GREEN), r(6, 21, 1, 1, GREEN),
        g("blink", r(9, 19, 2, 3, LIGHT)),                                  # cursor
    ]
    return svg("Linux DevOps pipeline", "".join(parts) + label("DEVOPS", BLUE))


def claude():
    big = [r(15, 4, 2, 16, CLAUDE), r(8, 11, 16, 2, CLAUDE), r(14, 10, 4, 4, CLAUDE),
           r(12, 8, 2, 2, CLAUDE), r(18, 8, 2, 2, CLAUDE), r(12, 14, 2, 2, CLAUDE), r(18, 14, 2, 2, CLAUDE),
           r(11, 7, 1, 1, CLAUDE), r(20, 7, 1, 1, CLAUDE), r(11, 16, 1, 1, CLAUDE), r(20, 16, 1, 1, CLAUDE)]
    small = [r(15, 6, 2, 12, CLAUDE), r(10, 11, 12, 2, CLAUDE), r(14, 10, 4, 4, CLAUDE),
             r(13, 9, 1, 1, CLAUDE), r(18, 9, 1, 1, CLAUDE), r(13, 14, 1, 1, CLAUDE), r(18, 14, 1, 1, CLAUDE)]
    parts = [
        g("spA", *big), g("spB", *small),
        r(3, 19, 11, 5, BORDER), r(4, 24, 2, 1, BORDER),                    # chat bubble
        *[g("dot", r(x, 21, 1, 1, LIGHT), style=f"animation-delay:{d}s") for x, d in ((5, 0), (8, .4), (11, .8))],
        *[g("blink", r(x, y, 1, 1, WHITE), style=f"animation-delay:{d}s")
          for x, y, d in ((25, 5, 0), (6, 6, .5), (27, 19, .25), (23, 22, .75))],
    ]
    return svg("AI-assisted development with Claude Code", "".join(parts) + label("CLAUDE", CLAUDE))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in (("ros2", ros2), ("edge-ai", edge), ("devops", devops), ("claude", claude)):
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", OUT / f"{name}.svg")
