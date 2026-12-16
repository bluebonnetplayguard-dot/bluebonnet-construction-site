"""Original SVG illustrations for the site (drawn in code, no stock art).

Line work uses class "d" (drawn on when it scrolls into view), fills use "f"
(fade in). Colors come from CSS custom properties so one drawing works on light
and dark backgrounds. Every drawing says it is an illustration.
"""
import math

def _defs(p):
    return f'''<defs>
<pattern id="{p}-clay" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="14" class="hatch"/></pattern>
<pattern id="{p}-fill" width="40" height="12" patternUnits="userSpaceOnUse"><line x1="0" y1="11" x2="26" y2="11" class="hatch"/></pattern>
<pattern id="{p}-grav" width="12" height="10" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.6" class="dot"/><circle cx="9" cy="8" r="1.3" class="dot"/></pattern>
<pattern id="{p}-conc" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="4" cy="5" r="1" class="dot"/><circle cx="13" cy="12" r=".8" class="dot"/><path d="M10 3l2 1.5-2.4.6z" class="dot"/></pattern>
</defs>'''

NODRAW = ("dash", "rebar", "perf", "walk", "motion")

def P(d, i=0, cls="d", extra=""):
    if any(w in cls.split() for w in NODRAW):
        return f'<path class="{cls} nd" style="--i:{i}" d="{d}"{extra}/>'
    return f'<path class="{cls} dr" pathLength="1" style="--i:{i}" d="{d}"{extra}/>'

def label(x1, y1, x2, y2, text, i=0, anchor="start", minor=False):
    tx = x2 + (8 if anchor == "start" else -8 if anchor == "end" else 0)
    ty = y2 + 5 if anchor != "middle" else (y2 - 8 if y2 < y1 else y2 + 18)
    m = " lbl-minor" if minor else ""
    return (f'<g class="lbl{m}"><circle class="f" style="--i:{i}" cx="{x1}" cy="{y1}" r="3.5"/>'
            f'{P(f"M{x1} {y1} L{x2} {y2}", i, "d leader")}'
            f'<text class="f" style="--i:{i}" x="{tx}" y="{ty}" text-anchor="{anchor}">{text}</text></g>')

def excavator(x, y, s=1.0, i=0):
    """Compact excavator, tracks resting on ground line y, starting at x."""
    t = f'translate({x} {y}) scale({s})'
    return f'''<g class="exc" transform="{t}">
{P("M0 -18 h150 a9 9 0 0 1 0 18 h-150 a9 9 0 0 1 0 -18z", i)}
<circle class="d dr" pathLength="1" style="--i:{i}" cx="12" cy="-9" r="5"/><circle class="d dr" pathLength="1" style="--i:{i}" cx="138" cy="-9" r="5"/>
{P("M15 -18 V-52 H55 L65 -78 H105 L112 -52 H140 V-18", i+1)}
{P("M60 -52 L68 -72 H100 L105 -52 Z", i+1, "d glass")}
{P("M112 -50 L170 -104 L202 -30", i+2, "d boom")}
{P("M128 -58 L160 -90", i+2, "d thin")}
{P("M202 -30 l22 4 l-4 24 l-24 -12 z", i+3)}
</g>'''

def wrap(svg_inner, vb, cls, title, desc, p, extra_attr=""):
    return (f'<svg class="art {cls}" viewBox="{vb}" role="img" aria-labelledby="{p}-t {p}-d" {extra_attr}>'
            f'<title id="{p}-t">{title}</title><desc id="{p}-d">{desc}</desc>{_defs(p)}{svg_inner}</svg>')

# ------------------------------------------------------------------ hero
def hero():
    p = "hx"
    ground = "M0 300 L120 300 L140 268 L640 268 L680 296 L760 304 L900 322 L1040 304 L1120 300 L1340 300 L1415 382 L1490 300 L1600 300"
    under = ground + " L1600 620 L0 620 Z"
    pipe = "M700 346 L885 352 M915 358 L1404 372"
    flow = "M700 346 L885 352 L915 358 L1404 372 L1418 382"
    rain = "".join(f'<line class="rain-drop" x1="{x}" y1="{y}" x2="{x-6}" y2="{y+18}" style="--r:{(k*0.37)%1.6:.2f}s"/>'
                   for k, (x, y) in enumerate([(790,150),(830,190),(870,140),(905,200),(945,160),(985,210),(1020,150),(860,230),(940,240),(1000,250)]))
    drops = "".join(f'<circle class="flow" r="4.5"><animateMotion dur="7s" begin="-{b}s" repeatCount="indefinite" path="{flow}"/></circle>'
                    for b in (0, 1.4, 2.8, 4.2, 5.6))
    inner = f'''
<path class="f soil" style="--i:2" d="{under}" fill="url(#{p}-clay)"/>
<path class="f padfill" style="--i:3" d="M120 300 L140 268 L640 268 L680 296 L680 300 Z" fill="url(#{p}-fill)"/>
{P("M120 300 L680 300", 2, "d dash")}
{P(ground, 0, "d grade")}
<g class="tree">{P("M60 300 V236", 1)}{P("M60 246 c-34 4 -40 -38 -14 -46 c-6 -26 34 -34 40 -10 c26 -6 34 30 10 40 c4 16 -20 22 -36 16", 1)}</g>
<rect class="f slab" style="--i:4" x="170" y="250" width="440" height="18" fill="url(#{p}-conc)"/>
{P("M170 250 h440 v18 h-440 z", 3)}
{P("M178 261 H602", 4, "d rebar")}
{P("M190 250 V150 H590 V250", 5)}{P("M170 152 L380 92 L610 152", 5)}
{P("M520 250 V196 H556 V250", 6, "d thin")}{P("M226 180 h64 v36 h-64z M320 180 h64 v36 h-64z M414 180 h64 v36 h-64z", 6, "d thin")}
<g class="bollards">{P("M622 268 v-44 a6 6 0 0 1 12 0 v44 M648 268 v-44 a6 6 0 0 1 12 0 v44", 6, "d accent")}{P("M612 268 v52 h32 v-52 M638 268 v52 h32 v-52", 6, "d dash")}</g>
<path class="f gravel" style="--i:7" d="{pipe}" stroke="url(#{p}-grav)"/>
{P(pipe, 7, "d pipe")}{P(pipe, 8, "d perf")}
{P("M885 322 V384 H915 V322", 8)}{P("M880 322 h40", 8, "d accent")}
<path class="f ditchwater" style="--i:9" d="M1398 372 L1415 382 L1432 372 Z"/>
{excavator(1150, 300, 1, 9)}
<g class="rain">{rain}</g>
<g class="flows">{drops}</g>
{label(630, 226, 700, 150, "Steel bollards", 11)}
{label(900, 322, 960, 252, "Graded swale", 11)}
{label(1404, 372, 1470, 452, "Outfall to ditch", 12)}
{label(400, 259, 330, 446, "Reinforced slab on a compacted pad", 12)}
{label(900, 384, 860, 480, "Catch basin", 13, "end")}
{label(760, 348, 700, 530, "Perforated pipe in gravel", 13, "end", minor=True)}
<text class="f note lbl-minor" style="--i:14" x="1110" y="452">Clay-rich native soil</text>
<g class="tb lbl-minor">{P("M1300 556 h290 v50 h-290 z M1300 580 h290", 14, "d thin")}<text class="f" style="--i:14" x="1312" y="574">Typical site section</text><text class="f" style="--i:14" x="1312" y="598">Illustration, not to scale</text></g>
'''
    return wrap(inner, "0 0 1600 620", "art--hero", "Illustration of a typical site section",
                "A building on a reinforced slab over a compacted pad, steel bollards, a graded swale with a catch basin, and a perforated drain pipe in gravel that carries water to a roadside ditch, with a compact excavator at work.",
                p, 'preserveAspectRatio="xMidYMax slice"')

# --------------------------------------------------------------- process
def process():
    p = "px"
    uneven = "M0 330 C120 318 200 345 300 336 S480 322 560 340 S760 352 860 334 S960 326 1000 330"
    flat = "M0 330 H1000"
    final = "M0 330 L80 330 L100 300 L420 300 L450 326 L600 348 L740 330 L1000 330"
    flow = "M470 384 L588 390 M612 392 L1000 404"
    drops = "".join(f'<circle class="flow" r="4"><animateMotion dur="5s" begin="-{b}s" repeatCount="indefinite" path="M470 384 L600 391 L1000 404"/></circle>' for b in (0, 1.25, 2.5, 3.75))
    stakes = "".join(P(f"M{x} 330 V292", 1, "d") + f'<path class="f flag" style="--i:1" d="M{x} 292 l16 5 l-16 5z"/>' for x in (100, 420, 470, 750))
    grass = "".join(f'<line x1="{x}" y1="{y}" x2="{x+3}" y2="{y-7}" class="grass"/>' for x, y in
                    [(20,330),(40,330),(60,330),(470,329),(500,333),(530,338),(660,342),(690,337),(720,333),(780,330),(820,330),(860,330),(900,330),(940,330),(980,330)])
    inner = f'''
<path class="soil" d="M0 330 H1000 V480 H0Z" fill="url(#{p}-clay)" opacity=".5"/>
<g data-on="1-2">{P(uneven, 0, "d grade")}</g>
<g data-on="3-5">{P(flat, 0, "d grade")}</g>
<g data-on="6-7">{P(final, 0, "d grade")}</g>
<g data-on="1-2" class="trees">{"".join(P(f"M{x} 336 V286 M{x} 294 c-26 2 -30 -30 -10 -36 c-4 -20 26 -26 30 -8 c20 -4 26 24 8 30", 1) for x in (210, 310, 660))}</g>
<g data-on="1-3"><ellipse class="water-fill" cx="560" cy="342" rx="62" ry="5"/></g>
<g data-on="1-5">{stakes}</g>
<g data-on="1">{P("M40 316 C200 300 400 312 560 318 S820 306 900 312", 2, "d walk")}<circle class="mark" cx="40" cy="316" r="7"/><circle class="mark-ring" cx="40" cy="316" r="14"/></g>
<g data-on="2" class="plan">{P("M100 250 V262 M100 256 H420 M420 250 V262 M470 250 V262 M470 256 H750 M750 250 V262", 2, "d dim")}
<text x="260" y="244" text-anchor="middle">Building pad</text><text x="610" y="244" text-anchor="middle">Drain run</text>
{P("M800 120 h150 v170 h-150z M820 160 h110 M820 184 h96 M820 208 h104 M820 232 h80 M820 268 h56", 3, "d sheet")}<text x="820" y="146" class="sheet-t">Written proposal</text></g>
<g data-on="3-5">{P("M940 330 V300 M970 330 V300 M1000 330 V300 M934 312 H1000", 2, "d accent")}</g>
<g data-on="3-5">{excavator(760, 330, .62, 2)}</g>
<g data-on="4">{P("M470 330 L478 404 L742 412 L750 330", 3, "d")}<path d="M770 330 q50 -34 100 0z" class="spoil"/></g>
<g data-on="4-7"><path d="{flow}" class="gravel" stroke="url(#{p}-grav)"/>{P(flow, 4, "d pipe")}{P(flow, 4, "d perf")}{P("M588 348 V398 H612 V348", 4)}</g>
<g data-on="5-7"><path class="padfill" d="M80 330 L100 300 L420 300 L450 330 Z" fill="url(#{p}-fill)"/>{P("M80 330 L100 300 L420 300 L450 330", 5)}</g>
<g data-on="5-7"><rect class="slab" x="120" y="282" width="280" height="18" fill="url(#{p}-conc)"/>{P("M120 282 h280 v18 h-280z", 5)}</g>
<g data-on="5">{P("M112 272 V300 M408 272 V300", 5, "d accent")}{P("M126 292 H394", 5, "d rebar")}</g>
<g data-on="6-7">{grass}</g>
<g data-on="7">{P("M140 282 V200 H380 V282 M124 202 L260 160 L396 202", 6)}{P("M330 282 V244 H356 V282", 6, "d thin")}</g>
<g data-on="7" class="flows">{drops}</g>
<g data-on="7">{P("M870 150 a32 32 0 1 0 0.1 0 M856 182 l10 10 l20 -22", 7, "d accent")}</g>
<g class="tb">{P("M770 428 h220 v36 h-220z", 8, "d thin")}<text x="782" y="452">Stage <tspan class="stage-n">1</tspan> of 7, illustration</text></g>
'''
    return wrap(inner, "10 110 990 370", "art--process", "Illustration of a project being built stage by stage",
                "The same lot shown through each stage: site walk, written proposal, clearing, underground drainage, pad and slab, final grade, and the finished project.", p)

# -------------------------------------------------------------- services
def drainage():
    p = "dr"
    soil_drops = "".join(f'<circle class="flow" r="3.5"><animateMotion dur="3.4s" begin="-{b}s" repeatCount="indefinite" path="M{x} {y} L415 350"/></circle>'
                         for b, (x, y) in [(0,(240,250)),(0.6,(600,240)),(1.2,(250,380)),(1.8,(610,370)),(2.4,(420,190))])
    grass = "".join(f'<line class="grass" x1="{x}" y1="170" x2="{x+3}" y2="162"/>' for x in list(range(130, 300, 16)) + list(range(546, 800, 16)))
    inner = f'''
<path class="soil" d="M110 170 H300 L310 400 H520 L530 170 H800 V500 H110Z" fill="url(#{p}-clay)" opacity=".7"/>
{P("M110 170 H300 M530 170 H800", 0, "d grade")}
{grass}
{P("M60 40 V230 H110 V40", 0)}<path class="f slab" style="--i:1" d="M60 210 h50 v20 h-50z" fill="url(#{p}-conc)"/>
{P("M96 40 h14 v120 h-14 z", 1, "d accent")}{P("M103 160 V196 Q103 214 122 214 H300", 2, "d dash")}
<path class="gravel-fill" d="M300 170 L310 400 H520 L530 170 Z" fill="url(#{p}-grav)"/>
{P("M300 170 L310 400 H520 L530 170", 1)}
{P("M312 176 L320 390 H510 L518 176", 2, "d dash")}
<circle class="f pipe-fill" style="--i:3" cx="415" cy="350" r="38"/>
{P("M415 312 a38 38 0 1 0 0.1 0", 3, "d pipe")}
{"".join(f'<circle class="f hole" style="--i:4" cx="{415+30*math.cos(a):.1f}" cy="{350+30*math.sin(a):.1f}" r="3"/>' for a in [k*math.pi/4 for k in range(8)])}
<path class="f water-fill" style="--i:4" d="M381 364 a38 38 0 0 0 68 0 z"/>
<circle class="f" style="--i:5" cx="415" cy="350" r="7" fill="none" stroke-width="2" stroke="currentColor"/><circle class="f" style="--i:5" cx="415" cy="350" r="2.5"/>
<g class="rain">{"".join(f'<line class="rain-drop" x1="{x}" y1="{y}" x2="{x-5}" y2="{y+16}" style="--r:{(k*0.41)%1.4:.2f}s"/>' for k,(x,y) in enumerate([(200,40),(260,80),(330,30),(400,90),(470,50),(560,70),(640,40),(700,90)]))}</g>
<g class="flows">{soil_drops}</g>
{label(103, 100, 170, 70, "Downspout tie-in", 6)}
{label(518, 220, 620, 120, "Filter fabric", 6)}
{label(470, 300, 650, 280, "Washed gravel", 7)}
{label(445, 340, 650, 340, "Perforated pipe", 7)}
{label(415, 350, 650, 410, "Flow toward the outfall", 8)}
<text class="f note" style="--i:9" x="130" y="470">Water in the soil moves into the gravel and leaves through the pipe.</text>
<text class="f note small" style="--i:9" x="130" y="490">French drain cross-section. Illustration, not to scale.</text>
'''
    return wrap(inner, "0 0 960 500", "", "French drain cross-section illustration",
                "A trench lined with filter fabric and filled with washed gravel around a perforated pipe, with a downspout piped underground into it.", p)

def sitework():
    p = "sw"
    inner = f'''
<path class="soil" d="M0 300 C150 280 250 330 400 310 S650 290 800 305 V500 H0Z" fill="url(#{p}-clay)" opacity=".6"/>
<path class="f padfill" style="--i:2" d="M120 300 L160 250 L560 250 L620 300 C560 296 500 300 400 310 C250 330 150 280 120 300Z" fill="url(#{p}-fill)"/>
{P("M0 300 C150 280 250 330 400 310 S650 290 800 305", 0, "d dash")}
{P("M0 300 L120 300 L160 250 L560 250 L620 300 L800 300", 1, "d grade")}
{P("M150 250 V300 M142 250 h16 M142 300 h16", 2, "d dim")}
{P("M700 200 L680 300 M700 200 L720 300 M700 200 L700 300", 3, "d thin")}{P("M690 186 h20 v14 h-20z", 3)}
<line class="laser" x1="690" y1="193" x2="0" y2="193"/>
{P("M260 250 V170 M254 188 h12 v12 h-12z", 4, "d accent")}
{excavator(330, 250, .8, 4)}
{P("M40 300 V250 M40 258 c-22 2 -26 -26 -8 -32 c-4 -18 24 -22 26 -6 c18 -4 22 22 6 28", 5, "d dash")}
{label(560, 302, 640, 380, "Original ground", 6)}
{label(380, 280, 320, 400, "Fill placed and compacted in lifts", 6, "end")}
{label(150, 275, 120, 380, "Pad height", 7, "end")}
{label(260, 193, 260, 120, "Grade set with a laser level", 7, "middle")}
{label(40, 236, 60, 140, "Clearing limits marked first", 8, "start", minor=True)}
<text class="f note small" style="--i:9" x="420" y="490">House or building pad. Illustration, not to scale.</text>
'''
    return wrap(inner, "0 0 960 500", "", "Building pad illustration",
                "A compacted building pad raised above the original ground, with its elevation set by a laser level and a compact excavator shaping the top.", p)

def concrete():
    p = "cc"
    def layer(y, i, cls, fill="", thick=0, name=""):
        x0 = 90
        top = f"M{x0} {y} H{x0+420} L{x0+520} {y-70} H{x0+100} Z"
        face = f"M{x0} {y} V{y+thick} H{x0+420} V{y} M{x0+420} {y+thick} L{x0+520} {y-70+thick} V{y-70}" if thick else ""
        f = f'<path class="f lay-fill {cls}" style="--i:{i}" d="{top}" {fill}/>' if fill else ""
        return f'<g class="layer" style="--k:{i}">{f}{P(top, i, "d " + cls)}{P(face, i) if face else ""}</g>'
    grid = "".join(f"M{100+k*42} 232 L{200+k*42} 162 " for k in range(10)) + "".join(f"M{100+k*10} {232-k*7} H{520+k*10} " for k in range(11))
    inner = f'''
<g class="explode">
{layer(430, 1, "sub", f'fill="url(#{p}-clay)"', 18)}
{layer(360, 2, "base", f'fill="url(#{p}-grav)"', 14)}
{layer(296, 3, "dash")}
<g class="layer" style="--k:4">{P(grid, 4, "d rebar")}{"".join(f'<path class="f chair" style="--i:4" d="M{x} {y} l-5 12 h10 z"/>' for x,y in [(160,222),(340,222),(250,190),(430,190),(520,178)])}</g>
{layer(170, 5, "slabtop", f'fill="url(#{p}-conc)"', 22)}
</g>
{label(612, 160, 650, 120, "Concrete", 6)}
{label(612, 200, 680, 200, "Steel reinforcement on chairs", 6)}
{label(612, 270, 680, 270, "Vapor barrier where specified", 7)}
{label(612, 336, 680, 336, "Compacted base", 7)}
{label(612, 406, 680, 406, "Prepared subgrade", 8)}
<text class="f note small" style="--i:9" x="90" y="490">Slab layers, exploded view. Illustration, not to scale.</text>
'''
    return wrap(inner, "0 0 960 500", "", "Exploded view of a concrete slab",
                "Layers of a slab separated top to bottom: concrete, reinforcement on chairs, vapor barrier, compacted base and prepared subgrade.", p)

def bollard():
    p = "bl"
    bol = ""
    for k, x in enumerate((470, 560, 650)):
        bol += (f'<path class="f slab" style="--i:{3+k}" d="M{x-30} 300 h82 v100 h-82z" fill="url(#{p}-conc)" opacity=".7"/>'
                + P(f"M{x-30} 300 v100 h82 v-100", 3+k, "d dash")
                + P(f"M{x} 380 V222 a11 11 0 0 1 22 0 V380", 3+k, "d accent")
                + P(f"M{x} 250 h22 M{x} 270 h22", 3+k, "d thin"))
    inner = f'''
<path class="soil" d="M0 300 H800 V500 H0Z" fill="url(#{p}-clay)" opacity=".5"/>
{P("M0 300 H800", 0, "d grade")}
{P("M40 300 V60 H420 V300 M40 90 H420 M140 90 V300 M280 90 V300 M300 300 V170 H360 V300", 1)}
{P("M60 110 h60 v170 h-60z M160 110 h100 v170 h-100z", 2, "d thin glass")}
{bol}
{P("M800 236 H760 q-24 0 -30 22 l-6 26 q0 14 14 14 H800", 6)}{P("M772 300 a14 14 0 1 0 28 0", 6, "d thin")}
{P("M690 250 h24 M684 266 h30", 7, "d thin motion")}
{label(581, 234, 600, 140, "Concrete-filled steel pipe", 8)}
{label(491, 230, 470, 120, "Cap and safety finish", 8, "end")}
{label(530, 380, 560, 450, "Concrete footing below grade", 9)}
<text class="f note small" style="--i:9" x="40" y="490">Bollards at a storefront. Illustration, not to scale.</text>
'''
    return wrap(inner, "0 0 960 500", "", "Bollard installation illustration",
                "Three concrete-filled steel bollards in front of a storefront, each set into a concrete footing below the sidewalk, with a vehicle stopped short of the building.", p)

def maintenance():
    p = "mt"
    wheel = "".join(P(f"M{x} 318 h36 v8 h-36z", 4, "d thin") for x in (90, 190, 410, 510))
    inner = f'''
{P("M20 300 H780 M20 310 H780", 0, "d grade")}
{P("M40 300 V80 H740 V300 M40 96 H740", 1)}
{P("M280 96 V300 M520 96 V300", 1, "d thin")}
{"".join(P(f"M{x} 112 h{w} v26 h-{w}z", 2, "d thin") for x,w in [(70,180),(310,180),(550,160)])}
{"".join(P(f"M{x} 160 h{w} v140 h-{w}z M{x+w//2} 160 v140", 3, "d thin glass") for x,w in [(70,180),(310,180),(550,160)])}
<path class="f vacant" style="--i:3" d="M311 161 h178 v138 h-178z"/>
{wheel}
{P("M640 300 v-10 h40 v10", 5, "d accent")}{P("M648 296 h24 M648 300 h24", 5, "d thin")}
{P("M250 300 v-40 a6 6 0 0 1 12 0 v40", 5, "d accent")}
{P("M720 300 V40 M720 46 h-30 v10 h30", 6, "d thin")}
{label(660, 292, 700, 380, "Drainage inlet", 7)}
{label(256, 270, 220, 380, "Bollards and wheel stops", 7, "end")}
{label(400, 250, 430, 400, "Make-ready between tenants", 8)}
{label(120, 306, 90, 440, "Curb and concrete repair", 8, "start")}
{label(705, 51, 640, 30, "Lighting and site features", 9, "end", minor=True)}
<text class="f note small" style="--i:9" x="430" y="490">Retail center elevation. Illustration, not to scale.</text>
'''
    return wrap(inner, "0 0 960 500", "", "Commercial property maintenance illustration",
                "A strip retail center with callouts for curb and concrete repair, bollards and wheel stops, a drainage inlet, lighting and a vacant suite getting make-ready work.", p)

def rollout():
    p = "ro"
    pins = ""
    for k, (x, y) in enumerate([(610, 120), (700, 250), (600, 360)]):
        pins += (f'<g class="pin" style="--k:{k}">{P(f"M{x} {y} c-16 -18 -16 -40 0 -40 s16 22 0 40z", 6+k, "d accent")}'
                 f'<path class="f tick" style="--i:{7+k}" d="M{x-7} {y-24} l5 5 l9 -10" fill="none"/>'
                 f'<text class="f" style="--i:{7+k}" x="{x+24}" y="{y-20}">Location {k+1}</text></g>')
    inner = f'''
{P("M60 70 H500 V430 H60 Z M70 80 H490 V420 H70 Z", 0)}
{P("M70 300 H250 M310 300 H490 M380 80 V200", 1, "d thin")}
{P("M250 300 a60 60 0 0 1 60 -60 M250 300 V240", 2, "d thin")}
{P("M220 430 a50 50 0 0 1 50 -50 M220 430 V380", 2, "d thin")}
{"".join(P(f"M{x} {y} h{w} v{h} h-{w}z", 3, "d accent") for x,y,w,h in [(110,120,140,24),(110,190,140,24),(290,330,170,40),(400,110,70,70)])}
{P("M610 120 C700 160 720 200 700 250 S620 320 600 360", 5, "d dash")}
{pins}
{label(180, 132, 150, 40, "Fixtures to the brand standard", 9, "start")}
{label(375, 350, 400, 470, "Counter and equipment installs", 9, "start", minor=True)}
<text class="f note small" style="--i:10" x="560" y="470">Tenant suite plan. Illustration.</text>
'''
    return wrap(inner, "0 0 960 500", "", "Remodel and rollout illustration",
                "A floor plan of a tenant suite with fixtures and a counter, next to a route linking three locations that each get the same checked-off scope.", p)

def lighting():
    p = "lt"
    eave = [(80, 240), (400, 110), (720, 240)]
    bulbs = ""
    k = 0
    for (x1, y1), (x2, y2) in zip(eave, eave[1:]):
        n = 15
        for j in range(n):
            t = j / n
            bulbs += f'<circle class="bulb" style="--b:{(k*0.17)%2:.2f}s" cx="{x1+(x2-x1)*t:.1f}" cy="{y1+(y2-y1)*t+6:.1f}" r="5"/>'
            k += 1
    tree = ""
    for j in range(16):
        a = j * 0.9
        tree += f'<circle class="bulb" style="--b:{(j*0.23)%2:.2f}s" cx="{660+ (18+j*3)*math.sin(a):.1f}" cy="{300+j*8:.1f}" r="4"/>'
    inner = f'''
{P("M0 440 H800", 0, "d grade")}
{P("M80 240 L400 110 L720 240 M120 224 V440 H680 V224", 1)}
{P("M330 440 V340 H400 V440 M170 300 h90 v70 h-90z M460 300 h90 v70 h-90z", 2, "d thin")}
{P("M80 246 L400 116 L720 246", 3, "d thin")}
{P("M660 290 L600 440 H720 Z", 3, "d thin")}
<g class="bulbs">{bulbs}{tree}</g>
{P("M760 440 L720 250 M790 440 L750 250 M766 410 h30 M758 370 h30 M750 330 h30 M742 290 h30", 4, "d thin")}
{label(560, 182, 600, 90, "Rooflines run straight, clipped every few inches", 5, "start", minor=True)}
<text class="f note small" style="--i:6" x="40" y="490">Roofline lighting. Illustration.</text>
'''
    return wrap(inner, "0 0 960 500", "art--lights", "Holiday lighting illustration",
                "A house roofline lined with evenly spaced lights, a lit tree in front, and a ladder against the eave.", p)

def renovation():
    p = "rn"
    inner = f"""
{P("M60 60 H560 V440 H60 Z M72 72 H548 V428 H72 Z", 0)}
{P("M330 72 V210 M330 300 V428", 1)}
{P("M330 210 a90 90 0 0 1 90 90 M330 210 h90", 2, "d thin")}
{P("M150 60 h120 M150 66 h120", 1, "d thin")}
{P("M72 428 H330", 3, "d accent")}
{P("M548 120 c22 0 22 30 0 30 c22 0 22 30 0 30 c22 0 22 30 0 30 c22 0 22 30 0 30 M548 120 c-22 0 -22 30 0 30 c-22 0 -22 30 0 30 c-22 0 -22 30 0 30 c-22 0 -22 30 0 30", 4, "d accent")}
{P("M60 34 H560 M60 26 v16 M560 26 v16", 5, "d dim")}
<text class="f note small" style="--i:5" x="310" y="20" text-anchor="middle">Every room measured before pricing</text>
{label(200, 428, 200, 452, "New drywall, taped and textured", 6, "middle")}
{label(566, 165, 640, 140, "Wall opened, patched and matched", 6)}
{label(420, 300, 640, 290, "Doors rehung, trim replaced", 7, "start", minor=True)}
{label(548, 380, 640, 380, "Primed and painted, two coats", 7, "start", minor=True)}
<text class="f note small" style="--i:8" x="640" y="470">Room plan. Illustration, not to scale.</text>
"""
    return wrap(inner, "0 0 960 500", "", "Home renovation floor plan illustration",
                "A floor plan of two rooms with a new drywall wall marked in orange, a patched wall section clouded for repair, a door swing and notes for trim and paint.", p)

def painting():
    p = "pt"
    patches = "".join(P(f"M{x-14} {y} a14 10 0 1 0 28 0 a14 10 0 1 0 -28 0", 3, "d accent") for x, y in [(430, 150), (500, 250), (450, 330)])
    inner = f"""
{P("M60 60 H580 V420 H60 Z", 0)}
<path class="f padfill" style="--i:2" d="M60 60 H330 V376 H60 Z" fill="url(#{p}-fill)"/>
{P("M330 60 V420", 2, "d dash")}
{patches}
{P("M60 380 H580 M60 420 H580", 1, "d thin")}
{P("M60 376 H580", 4, "d accent")}
{P("M318 150 h24 v110 h-24 z", 5)}
{P("M342 205 h26 v60 L470 470", 5, "d thin")}
{label(430, 150, 640, 110, "Holes and dings patched and sanded", 6)}
{label(580, 230, 640, 210, "Repairs primed, then two finish coats", 6)}
{label(500, 376, 640, 300, "Edges taped, floors covered", 7, "start", minor=True)}
{label(560, 400, 640, 380, "Baseboard and trim painted", 7, "start", minor=True)}
<text class="f note small" style="--i:8" x="640" y="460">Wall elevation. Illustration, not to scale.</text>
"""
    return wrap(inner, "0 0 960 500", "", "Interior painting illustration",
                "A wall elevation half rolled with fresh paint, patched spots on the unpainted half, a roller on a pole, taped edges and painted baseboard.", p)

SERVICE_ART = {"drainage": drainage, "sitework": sitework, "concrete": concrete, "bollard": bollard,
               "maintenance": maintenance, "rollout": rollout, "lighting": lighting,
               "renovation": renovation, "painting": painting}

# ----------------------------------------------------------- before/after
def yard(after: bool):
    p = "ya" if after else "yb"
    house = P("M40 300 V130 H230 V300 M24 132 L135 80 L246 132", 0) + P("M150 300 V246 H180 V300 M70 170 h50 v40 h-50z", 1, "d thin") + f'<path class="slab" d="M34 300 h204 v16 h-204z" fill="url(#{p}-conc)"/>'
    if after:
        g = "M0 316 L230 300 L380 306 L560 326 L700 310 L800 306"
        extra = (f'<path class="gravel" d="M400 360 L800 380" stroke="url(#{p}-grav)"/>' + P("M400 360 L800 380", 2, "d pipe") + P("M400 360 L800 380", 2, "d perf")
                 + P("M545 326 V372 H575 V326", 3) + "".join(f'<line class="grass" x1="{x}" y1="{301+ (x-230)*0.03 if x<560 else 312}" x2="{x+3}" y2="{294+ (x-230)*0.03 if x<560 else 305}"/>' for x in range(250, 790, 22))
                 + "".join(f'<circle class="flow" r="4"><animateMotion dur="4s" begin="-{b}s" repeatCount="indefinite" path="M400 360 L800 380"/></circle>' for b in (0, 1, 2, 3))
                 + label(560, 326, 600, 230, "Swale and catch basin", 4) + label(240, 301, 300, 210, "Ground slopes away from the slab", 4) + label(700, 375, 680, 440, "French drain to the outfall", 5, "end"))
        title, desc = "After: graded away with a swale and French drain", "The yard now slopes away from the house into a swale with a catch basin and a French drain that carries water off. The yard is dry."
    else:
        g = "M0 316 L230 304 L500 290 L800 276"
        extra = ('<path class="water-fill" d="M230 302 Q300 312 380 298 L380 300 Q300 296 238 300z"/><ellipse class="water-fill" cx="300" cy="301" rx="80" ry="6"/>'
                 + "".join(P(f"M{x} {y} c6 -18 14 -18 18 0 c4 -14 12 -14 14 0", 3, "d thin") for x, y in [(600, 285), (650, 282), (700, 279), (740, 277)])
                 + "".join(f'<line class="rain-drop" x1="{x}" y1="{y}" x2="{x-5}" y2="{y+16}" style="--r:{(k*0.4)%1.4:.2f}s"/>' for k, (x, y) in enumerate([(300,80),(380,120),(460,70),(540,130),(620,90),(700,150)]))
                 + label(300, 301, 360, 210, "Water stands against the foundation", 4) + label(640, 282, 660, 200, "Brush and soft ground", 4, "start"))
        title, desc = "Before: water runs toward the house", "The yard slopes toward the house, so water stands against the foundation after rain, with brush and soft ground beyond."
    inner = f'<path class="soil" d="{g} V420 H0Z" fill="url(#{p}-clay)" opacity=".5"/>{house}{P(g, 0, "d grade")}{extra}<text class="note small" x="560" y="410">Illustration, not a job photo.</text>'
    return wrap(inner, "0 0 800 420", "art--yard", title, desc, p)

# --------------------------------------------------------------------- map
def area_map(areas, base):
    """Schematic map: true scale west of Houston, east of Houston compressed so
    Beaumont and Lake Charles fit without shrinking the Tomball cluster."""
    k = 620.0
    lon0, lat0, lonH = -96.05, 30.42, -95.37
    kx = k * math.cos(math.radians(30))
    def xy(lat, lon):
        if lon <= lonH:
            x = 40 + (lon - lon0) * kx
        else:
            x = 40 + (lonH - lon0) * kx + (lon - lonH) * kx * 0.4
        return x, 30 + (lat0 - lat) * k
    look = {a[0]: a for a in areas}
    pts = {a[0]: xy(a[3], a[4]) for a in areas}
    b = look[base]
    rings = ""
    for r in (25,):
        dlat = r / 69.0
        dlon = r / (69.0 * math.cos(math.radians(b[3])))
        ring_pts = [xy(b[3] + dlat * math.sin(t), b[4] + dlon * math.cos(t)) for t in [j * math.pi / 60 for j in range(121)]]
        rings += '<path class="ring" d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in ring_pts) + '"/>'
        lx, ly = xy(b[3] + dlat * 0.80, b[4] - dlon * 0.60)
        rings += f'<text class="ring-t" x="{lx:.1f}" y="{ly:.1f}" text-anchor="end">{r} mi</text>'
    def route(names):
        return "M" + " L".join(f"{pts[n][0]:.1f} {pts[n][1]:.1f}" for n in names)
    topo = "".join(f'<path class="topo" d="M0 {70+j*44} C200 {50+j*44+(j%3)*14} 420 {100+j*44} 640 {70+j*44-(j%2)*18} S860 {90+j*44} 920 {74+j*44}"/>' for j in range(9))
    offs = {"tomball": (12, -12, "start"), "magnolia": (-12, -10, "end"), "cypress": (-12, 18, "end"), "spring": (12, 16, "start"),
            "the-woodlands": (12, 2, "start"), "conroe": (12, -4, "start"), "hockley": (-12, 18, "end"), "katy": (0, 26, "middle"),
            "houston": (14, 6, "start"), "waller": (-12, -8, "end"), "beaumont": (0, -16, "middle"), "lake-charles": (0, -16, "middle")}
    dots = ""
    for a in areas:
        x, y = pts[a[0]]
        dx, dy, an = offs[a[0]]
        cls = "city city--base" if a[0] == base else "city"
        dots += (f'<g class="{cls}" data-city="{a[0]}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{9 if a[0]==base else 6}"/>'
                 f'<circle class="halo" cx="{x:.1f}" cy="{y:.1f}" r="16"/><text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{an}">{a[1]}</text></g>')
    hx, hy = pts["houston"]; bx2, by2 = pts["beaumont"]
    H = max(y for _, y in pts.values()) + 90
    inner = f'''{topo}{rings}
<path class="hwy" d="{route(["katy","houston"])} L{(hx+bx2)/2:.1f} {(hy+by2)/2+12:.1f} L{bx2:.1f} {by2:.1f} L{pts["lake-charles"][0]:.1f} {pts["lake-charles"][1]:.1f}"/>
<path class="hwy" d="{route(["houston","spring","the-woodlands","conroe"])}"/>
<text class="hwy-t" x="{(hx+bx2)/2:.1f}" y="{(hy+by2)/2+34:.1f}">I-10</text>
<text class="hwy-t" x="{(pts["houston"][0]+pts["spring"][0])/2+10:.1f}" y="{(pts["houston"][1]+pts["spring"][1])/2+40:.1f}">I-45</text>
{dots}
<text class="note small" x="40" y="{H-34:.0f}">Schematic map. Distances east of Houston are shortened to fit.</text><text class="note small" x="40" y="{H-12:.0f}">The ring is 25 straight-line miles from our Tomball office.</text>'''
    return (f'<svg class="art art--map" viewBox="0 0 920 {H:.0f}" role="img" aria-labelledby="mp-t"><title id="mp-t">Schematic map of the Bluebonnet service area around Tomball, Texas</title>{inner}</svg>')

def miles(a, b):
    R = 3958.8
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2 * R * math.asin(math.sqrt(h))
