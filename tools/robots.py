# SVG "characters" drawn from the lab photos (top views). Each function returns an <svg> string.

def _prop3(x, y, ccw=False, r=62):
    blade = ('<path d="M0,0 C9,-12 15,-{r1} 4,-{r} C-5,-{r1} -7,-12 0,0Z" fill="rgba(214,219,224,0.78)" '
             'stroke="rgba(110,116,122,0.7)" stroke-width="1.2"/>').format(r=r, r1=int(r * 0.8))
    blades = "".join('<g transform="rotate(%d)">%s</g>' % (a, blade) for a in (0, 120, 240))
    return ('<g transform="translate(%d,%d)"><circle r="%d" fill="rgba(255,255,255,0.07)"/>'
            '<g class="prop%s"><circle r="%d" fill="none"/>%s</g></g>') % (x, y, r, " ccw" if ccw else "", r, blades)


def _motor(x, y):
    return ('<g transform="translate(%d,%d)"><circle r="18" fill="#1e1e1e"/><circle r="12" fill="#a8844f"/>'
            '<circle r="12" fill="none" stroke="#5c4524" stroke-width="2" stroke-dasharray="3 3"/>'
            '<circle r="4" fill="#e8e8e8"/></g>') % (x, y)


def voxl(cls="", label="ModalAI VOXL quadrotor (illustration)"):
    arms = ""
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        arms += '<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (sx * 22, sy * 34, sx * 100, sy * 100)
    tape = ""
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        tape += '<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (sx * 70, sy * 72, sx * 84, sy * 86)
    motors = "".join(_motor(sx * 100, sy * 100) for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
    props = (_prop3(-100, -100) + _prop3(100, -100, True) + _prop3(-100, 100, True) + _prop3(100, 100))
    return f'''<svg class="robot voxl {cls}" viewBox="-170 -170 340 340" role="img" aria-label="{label}">
  <g stroke="#161616" stroke-width="17" stroke-linecap="round">{arms}</g>
  <g stroke="#9aa3ab" stroke-width="20">{tape}</g>
  {motors}
  <path d="M-30,-20 C-60,-40 -70,-70 -86,-84 M30,-20 C60,-40 70,-70 86,-84" stroke="#c62828" stroke-width="3" fill="none"/>
  <rect x="-44" y="-74" width="88" height="148" rx="12" fill="#141414"/>
  <rect x="-48" y="-78" width="96" height="80" rx="7" fill="#1d7a46" stroke="#0e4f2b" stroke-width="2"/>
  <g fill="#62b8b8"><circle cx="-38" cy="-68" r="5"/><circle cx="38" cy="-68" r="5"/><circle cx="-38" cy="-8" r="5"/><circle cx="38" cy="-8" r="5"/></g>
  <circle cx="-16" cy="-40" r="14" fill="#222"/><g class="spin fan" stroke="#555" stroke-width="2"><line x1="-16" y1="-52" x2="-16" y2="-28"/><line x1="-28" y1="-40" x2="-4" y2="-40"/></g>
  <rect x="6" y="-62" width="30" height="8" rx="1" fill="#e9e9e9"/><rect x="6" y="-48" width="22" height="6" fill="#101010"/>
  <rect x="10" y="-34" width="10" height="16" fill="#cfcfcf"/><rect x="22" y="-34" width="10" height="16" fill="#cfcfcf"/>
  <circle cx="34" cy="-14" r="5" fill="#3dff72" class="led"/>
  <path d="M-20,6 C-6,14 6,14 20,6" stroke="#e5b400" stroke-width="3" fill="none"/>
  <circle cx="0" cy="40" r="31" fill="#1b1b1b" stroke="#353535" stroke-width="3"/>
  <text x="0" y="46" text-anchor="middle" font-family="system-ui, sans-serif" font-weight="700" font-size="15" fill="#e6e6e6">M8N</text>
  <path d="M0,18 l-6,9 h12 z" fill="#e6e6e6"/>
  <circle cx="20" cy="26" r="5" fill="#4d8bff" class="led blue"/>
  {props}
</svg>'''


def microquad(cls="", label="Small quadrotor (illustration)"):
    def prop2(x, y, ccw=False):
        return ('<g transform="translate(%d,%d)"><circle r="40" fill="rgba(255,255,255,0.06)"/><g class="prop%s"><circle r="41" fill="none"/>'
                '<ellipse cx="0" cy="-20" rx="7" ry="21" fill="#1a1a1a"/><ellipse cx="0" cy="20" rx="7" ry="21" fill="#1a1a1a"/>'
                '<circle r="5" fill="#cfcfcf"/></g></g>') % (x, y, " ccw" if ccw else "")
    arms = "".join('<line x1="0" y1="0" x2="%d" y2="%d"/>' % (sx * 62, sy * 62) for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
    leds = "".join('<rect x="%d" y="%d" width="5" height="5" fill="#eee"/>' % (sx * 36 - 2, sy * 36 - 2) for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)))
    return f'''<svg class="robot micro {cls}" viewBox="-110 -110 220 220" role="img" aria-label="{label}">
  <g stroke="#2e2e2e" stroke-width="11" stroke-linecap="round">{arms}</g>{leds}
  <rect x="-22" y="-28" width="44" height="56" rx="5" fill="#d9dde1" stroke="#8a9096" stroke-width="2"/>
  <g stroke="#222" stroke-width="3"><line x1="-22" y1="-14" x2="22" y2="-14"/><line x1="-22" y1="2" x2="22" y2="2"/><line x1="-22" y1="16" x2="22" y2="16"/></g>
  <path d="M-4,28 v20 M4,28 v20" stroke-width="3" stroke="#c62828"/><path d="M4,28 v20" stroke-width="3" stroke="#111"/>
  {prop2(-62, -62)}{prop2(62, -62, True)}{prop2(-62, 62, True)}{prop2(62, 62)}
</svg>'''


def jackal_group():
    """Jackal top view as an SVG <g>, heading +x, about 220 x 170 units, centred on 0,0."""
    wheels = ""
    for x in (-72, 26):
        for y in (-84, 62):
            wheels += '<rect x="%d" y="%d" width="50" height="22" rx="7" fill="#151515"/>' % (x, y)
            wheels += ''.join('<line x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x + 8 + i * 9, y + 2, x + 8 + i * 9, y + 20) for i in range(4))
    bolts = "".join('<circle cx="%d" cy="%d" r="3.5"/>' % (x, y) for x, y in ((-70, -38), (-70, 38), (-30, -38), (-30, 38), (70, -38), (70, 40), (0, 0)))
    return f'''<g class="jackal-g">
    <g stroke="#333" stroke-width="2">{wheels}</g>
    <path d="M-100,-56 h188 l14,16 v80 l-14,16 h-188 a10,10 0 0 1 -10,-10 v-92 a10,10 0 0 1 10,-10z" fill="#f2b705" stroke="#a87b00" stroke-width="3"/>
    <rect x="-92" y="-48" width="176" height="96" rx="7" fill="#2b2b2b"/>
    <rect x="-8" y="-36" width="64" height="66" rx="3" fill="#222" stroke="#3a3a3a" stroke-width="2"/>
    <g fill="#555">{bolts}</g>
    <line x1="-62" y1="-30" x2="16" y2="-42" stroke="#0e0e0e" stroke-width="5" stroke-linecap="round"/>
    <line x1="-60" y1="34" x2="18" y2="26" stroke="#0e0e0e" stroke-width="5" stroke-linecap="round"/>
    <path d="M-80,-12 C-40,-30 0,10 40,-6" stroke="#111" stroke-width="2" fill="none"/>
    <rect x="66" y="-26" width="16" height="40" rx="3" fill="#e3e3e3"/><g stroke="#9a9a9a">{''.join('<line x1="69" y1="%d" x2="79" y2="%d"/>' % (y, y) for y in range(-20, 12, 6))}</g>
    <rect x="-90" y="-8" width="14" height="32" rx="3" fill="#e3e3e3"/>
    <circle cx="58" cy="38" r="8" fill="#111" stroke="#444" stroke-width="3"/>
    <g transform="translate(26,-2)">
      <ellipse cx="0" cy="0" rx="17" ry="14" fill="#ffd60a" stroke="#d4a900" stroke-width="1.5"/>
      <circle cx="10" cy="-4" r="10" fill="#ffd60a" stroke="#d4a900" stroke-width="1.5"/>
      <path d="M18,-6 l9,3 l-9,3z" fill="#ff7a00"/><circle cx="12" cy="-8" r="1.8" fill="#111"/>
    </g>
  </g>'''


def jackal(cls="", label="Clearpath Jackal ground robot (illustration)"):
    return f'<svg class="robot jackal {cls}" viewBox="-125 -100 250 200" role="img" aria-label="{label}">{jackal_group()}</svg>'


CONE = ('<g transform="translate({x},{y})"><circle r="46" fill="none" stroke="rgba(255,140,70,0.45)" stroke-width="2" stroke-dasharray="6 6"/>'
        '<rect x="-25" y="-25" width="50" height="50" rx="7" fill="#1e1e1e"/><circle r="21" fill="#f26b1d"/>'
        '<circle r="14" fill="none" stroke="#fff" stroke-width="4"/><circle r="6" fill="#a63c08"/></g>')
