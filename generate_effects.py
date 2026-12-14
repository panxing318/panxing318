"""Generate dependency-free animated SVG effects for the GitHub profile."""
from pathlib import Path
from random import Random
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
GREEN = "#64F4D2"
CYAN = "#39D5FF"
MUTED = "#21453F"


def motion(attribute, start, end, duration, phase=0):
    return (
        f'<animate attributeName="{attribute}" values="{start};{end};{start}" '
        f'dur="{duration:.2f}s" begin="-{phase:.2f}s" repeatCount="indefinite" />'
    )


def particle_field():
    rng = Random(318)
    nodes = []
    for index in range(24):
        x = 70 + (index % 8) * 150 + rng.randint(-18, 18)
        y = 78 + (index // 8) * 67 + rng.randint(-13, 13)
        dx = rng.randint(-32, 32)
        dy = rng.randint(-22, 22)
        duration = rng.uniform(7, 13)
        phase = rng.uniform(0, duration)
        nodes.append((x, y, x + dx, y + dy, duration, phase))

    edges = []
    for index in range(24):
        if index % 8 != 7:
            edges.append((index, index + 1))
        if index < 16:
            edges.append((index, index + 8))
        if index < 15 and index % 8 != 7 and index % 3 == 0:
            edges.append((index, index + 9))

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" role="img" aria-labelledby="title desc">',
        '<title id="title">Animated neural particle field</title>',
        '<desc id="desc">Drifting AI particles, breathing connections, moving data packets and a scanning line.</desc>',
        '<defs>',
        f'<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
        '<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#050807"/><stop offset=".5" stop-color="#0B1512"/><stop offset="1" stop-color="#050807"/></linearGradient>',
        '</defs>',
        '<rect width="1200" height="260" rx="8" fill="url(#fade)"/>',
    ]
    for x in range(0, 1201, 50):
        out.append(f'<line x1="{x}" y1="38" x2="{x}" y2="245" stroke="{MUTED}" stroke-width=".5" opacity=".22"/>')
    for y in range(45, 246, 40):
        out.append(f'<line x1="0" y1="{y}" x2="1200" y2="{y}" stroke="{MUTED}" stroke-width=".5" opacity=".22"/>')
    out.extend([
        f'<text x="20" y="23" fill="{GREEN}" font-family="monospace" font-size="12" letter-spacing="2">NEURAL_PARTICLE_FIELD // LIVE</text>',
        f'<text x="1180" y="23" text-anchor="end" fill="{CYAN}" font-family="monospace" font-size="11">24 NODES · DATA PACKETS · SIGNAL SCAN</text>',
    ])

    for edge_index, (a, b) in enumerate(edges):
        na, nb = nodes[a], nodes[b]
        color = GREEN if edge_index % 3 else CYAN
        out.append(f'<line stroke="{color}" stroke-width=".75" opacity=".26">')
        out.append(motion("x1", na[0], na[2], na[4], na[5]))
        out.append(motion("y1", na[1], na[3], na[4], na[5]))
        out.append(motion("x2", nb[0], nb[2], nb[4], nb[5]))
        out.append(motion("y2", nb[1], nb[3], nb[4], nb[5]))
        out.append(f'<animate attributeName="opacity" values=".12;.42;.12" dur="{5 + edge_index % 4}s" repeatCount="indefinite"/>')
        out.append('</line>')

    labels = {1: "LLM", 6: "DATA", 10: "RISK", 14: "ALPHA", 20: "SIGNAL"}
    for index, node in enumerate(nodes):
        x, y, x2, y2, duration, phase = node
        color = GREEN if index % 3 else CYAN
        out.append(f'<circle r="{2.4 + index % 3}" fill="{color}" filter="url(#glow)">')
        out.append(motion("cx", x, x2, duration, phase))
        out.append(motion("cy", y, y2, duration, phase))
        out.append(f'<animate attributeName="opacity" values=".45;1;.45" dur="{2.5 + index % 4}s" repeatCount="indefinite"/>')
        out.append('</circle>')
        if index in labels:
            out.append(f'<text x="{x + 8}" y="{y - 8}" fill="{color}" opacity=".75" font-family="monospace" font-size="9">{labels[index]}</text>')

    for index in range(8):
        start = nodes[index * 2]
        end = nodes[index * 2 + 8]
        path = f'M {start[0]} {start[1]} L {end[0]} {end[1]}'
        out.append(f'<circle r="2.8" fill="#FFFFFF" filter="url(#glow)"><animateMotion path="{path}" dur="{3.5 + index * .35:.2f}s" begin="-{index * .6:.2f}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;0" dur="{3.5 + index * .35:.2f}s" repeatCount="indefinite"/></circle>')

    out.extend([
        f'<line y1="38" y2="245" stroke="{GREEN}" stroke-width="1.2" opacity=".65" filter="url(#glow)"><animate attributeName="x1" values="-40;1240" dur="5.5s" repeatCount="indefinite"/><animate attributeName="x2" values="-40;1240" dur="5.5s" repeatCount="indefinite"/></line>',
        f'<rect x="20" y="238" width="1160" height="2" fill="{MUTED}"/><rect x="20" y="238" width="180" height="2" fill="{GREEN}"><animate attributeName="x" values="20;1000;20" dur="9s" repeatCount="indefinite"/></rect>',
        '</svg>',
    ])
    return "\n".join(out)


def pixel_rain():
    rng = Random(505)
    symbols = ["0", "1", "{", "}", "[", "]", "+", "=", "λ", "Δ", "Σ", "α", "β", "μ", "σ"]
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="110" viewBox="0 0 1200 110" role="img" aria-labelledby="title desc">',
        '<title id="title">Animated pixel data rain</title>',
        '<desc id="desc">Falling pixels, binary digits and quantitative symbols in green and cyan.</desc>',
        '<defs><linearGradient id="bg" x1="0" x2="1"><stop stop-color="#050807" stop-opacity=".2"/><stop offset=".5" stop-color="#0B1512"/><stop offset="1" stop-color="#050807" stop-opacity=".2"/></linearGradient></defs>',
        '<rect width="1200" height="110" fill="url(#bg)"/>',
        f'<text x="18" y="18" fill="{GREEN}" font-family="monospace" font-size="10" letter-spacing="2">PIXEL_DATA_STREAM // QUANTIZED_SIGNAL</text>',
        f'<text x="1182" y="18" text-anchor="end" fill="{CYAN}" font-family="monospace" font-size="10">01001001 01001110 01010100</text>',
    ]
    for column in range(38):
        x = 18 + column * 31
        out.append(f'<line x1="{x}" y1="28" x2="{x}" y2="106" stroke="{MUTED}" stroke-width=".5" opacity=".25"/>')
        for item in range(3):
            duration = rng.uniform(2.8, 6.8)
            phase = rng.uniform(0, duration)
            color = GREEN if (column + item) % 3 else CYAN
            symbol = rng.choice(symbols)
            size = rng.choice([8, 9, 10, 11])
            out.append(f'<text x="{x}" y="-20" fill="{color}" font-family="monospace" font-size="{size}" opacity="0">')
            out.append(f'{symbol}<animate attributeName="y" values="-20;125" dur="{duration:.2f}s" begin="-{phase:.2f}s" repeatCount="indefinite"/>')
            out.append(f'<animate attributeName="opacity" values="0;1;.65;0" keyTimes="0;.18;.78;1" dur="{duration:.2f}s" begin="-{phase:.2f}s" repeatCount="indefinite"/></text>')
        duration = rng.uniform(3.5, 7.5)
        phase = rng.uniform(0, duration)
        size = rng.choice([3, 4, 5, 7])
        out.append(f'<rect x="{x - 2}" y="-12" width="{size}" height="{size}" fill="{GREEN}" opacity="0">')
        out.append(f'<animate attributeName="y" values="-12;120" dur="{duration:.2f}s" begin="-{phase:.2f}s" repeatCount="indefinite"/>')
        out.append(f'<animate attributeName="opacity" values="0;.9;.5;0" dur="{duration:.2f}s" begin="-{phase:.2f}s" repeatCount="indefinite"/></rect>')
    out.extend([
        f'<rect x="0" y="0" width="1200" height="1" fill="{CYAN}" opacity=".45"><animate attributeName="y" values="26;108;26" dur="3.8s" repeatCount="indefinite"/></rect>',
        f'<text x="18" y="103" fill="{MUTED}" font-family="monospace" font-size="9">[ AI_CORE: ONLINE ] [ DATA_STREAM: SYNCED ] [ MARKET_SIGNAL: SCANNING ]</text>',
        '</svg>',
    ])
    return "\n".join(out)


def main():
    ASSETS.mkdir(exist_ok=True)
    outputs = {
        "particle-field.svg": particle_field(),
        "pixel-rain.svg": pixel_rain(),
    }
    for name, content in outputs.items():
        ElementTree.fromstring(content)
        path = ASSETS / name
        path.write_text(content, encoding="utf-8")
        print(f"Generated {path.relative_to(ROOT)} ({len(content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
