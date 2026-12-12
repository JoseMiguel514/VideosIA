"""classroom: a school classroom for tests and lessons (saved set; metadata in classroom.json).

Built for "sinking grades". Back wall (y -13): a big green chalkboard ("FINAL EXAM", "50 QUESTIONS", sums) with a
chalk tray, a wall clock on screen-right whose red second hand TICKS (one step per second, animated in the set),
alphabet strip and posters. Teacher's desk (with an apple and a paper stack) right of the board at (10.5, -8.5).
Student desks with test papers in rows that leave the middle free: back row y -4 at x +-7.5 / +-13, a row behind
it at y -8.5 on the left, a front row y +7.5 at x +-7.5 / +-13 (front desks are occluders, hidden when they block).
Left wall: three daylight windows. Right wall: door, cubbies. Front wall (y +11): cork board, flag, posters.
Indoor: every wall and the ceiling are cutaways. The acting area is x -5..5, y -2..4 (pits need ~2 studs clear).
"""
import math

import bpy

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, occluder


def _disk_y(B, cx, y, cz, r, depth, m, sides=28, face=1):
    """A round disk (clock face) facing +y (face=1) or -y, centred at (cx, y, cz), `depth` thick toward the wall."""
    vs, fs = B.parts.setdefault(m, ([], []))
    o = len(vs)
    for yy in (y, y - face * depth):
        for k in range(sides):
            a = 2 * math.pi * k / sides
            vs.append((cx + r * math.cos(a), yy, cz + r * math.sin(a)))
    fs.append(tuple(o + k for k in range(sides)))
    fs.append(tuple(o + sides + k for k in reversed(range(sides))))
    for k in range(sides):
        k2 = (k + 1) % sides
        fs.append((o + k, o + sides + k, o + sides + k2, o + k2))


def _hand(name, pivot, length, width, m, depth=0.05):
    """A clock hand as its own object, origin at the clock centre, pointing up (+z) at rotation 0."""
    me = bpy.data.meshes.new(name)
    w, L, b = width / 2, length, length * 0.18
    vs = []
    for y in (0.0, -depth):
        vs += [(-w, y, -b), (w, y, -b), (w, y, L), (-w, y, L)]
    fs = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    me.from_pydata(vs, [], fs)
    me.materials.append(m)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = pivot
    return ob


def _tick(ob, start_deg, step_deg, fps=24, secs=150):
    """Ticking hand: holds, then jumps one step at every whole second (a 1-frame snap)."""
    ob.rotation_euler = (0.0, math.radians(start_deg), 0.0)
    ob.keyframe_insert("rotation_euler", index=1, frame=1)
    for s in range(1, secs):
        f = 1 + s * fps
        ob.rotation_euler = (0.0, math.radians(start_deg + step_deg * (s - 1)), 0.0)
        ob.keyframe_insert("rotation_euler", index=1, frame=f - 1)
        ob.rotation_euler = (0.0, math.radians(start_deg + step_deg * s), 0.0)
        ob.keyframe_insert("rotation_euler", index=1, frame=f)


def _desk(name, x, y, rng, top, metal, seat, paper, ink, chair_side=1, occ=False, paper_on=True):
    """A student desk (top at z 2.6) with its chair on the `chair_side` (+1: +y) and a test paper on top."""
    B = Batch(name)
    B.box((x, y, 2.55), (3.0, 2.1, 0.22), top)
    for dx in (-1.3, 1.3):
        for dy in (-0.85, 0.85):
            B.box((x + dx, y + dy, 1.22), (0.16, 0.16, 2.44), metal)
    B.box((x, y - 0.6 * chair_side, 2.05), (2.6, 0.9, 0.12), metal)            # book shelf under the top
    B.box((x - 0.5, y - 0.6 * chair_side, 2.25), (0.9, 0.7, 0.28), rng.choice(ink))   # a book on it
    cy = y + chair_side * 1.9                                                    # chair
    B.box((x, cy, 1.55), (1.8, 1.6, 0.18), seat)
    B.box((x, cy + chair_side * 0.75, 2.6), (1.8, 0.16, 1.9), seat)
    for dx in (-0.75, 0.75):
        for dy in (-0.6, 0.6):
            B.box((x + dx, cy + dy, 0.75), (0.13, 0.13, 1.5), metal)
    if paper_on:
        yaw = rng.uniform(-14, 14)
        B.box((x + rng.uniform(-0.4, 0.4), y, 2.68), (1.3, 1.7, 0.03), paper, yaw=yaw)
        for i in range(5):
            B.box((x, y + 0.55 - i * 0.28, 2.70), (0.9, 0.05, 0.01), ink[0], yaw=yaw)
    objs = B.build()
    if occ:
        occluder(objs)
    return objs


def build(rng, lk):
    X0, X1, Y0, Y1, H = -18.0, 18.0, -13.0, 11.0, 11.0
    floor = K.checker_mat("cr_floor", "#efe6d2", "#c7d8ea", 3.0, rough=0.2)
    plane("cr_floor", X0 - 40, Y0 - 40, X1 + 40, Y1 + 40, 0.0, floor)
    low, wall = mat("cr_low", "#f2a65a", 0.6), mat("cr_wall", "#fdf3df", 0.8)
    trim, dark = mat("cr_trim", "#ffffff", 0.5), mat("cr_dark", "#3a2f2a", 0.6)
    wood, board = mat("cr_wood", "#b9773f", 0.55), mat("cr_board", "#1f5a43", 0.85)
    chalk = "#f8fafc"
    pcols = [mat("cr_poster%d" % i, c, 0.6) for i, c in enumerate(
        ("#ff6f3c", "#ffc93c", "#ff4f8b", "#7b5cff", "#2ec4ff", "#5bd16a"))]
    sky = emit_mat("cr_window", "#cfeaff", 1.6)
    red = mat("cr_red", "#ef4444", 0.45)

    def wall_group(name, center, size, p, n, extra=None):
        B = Batch(name)
        cx, cy = center
        B.box((cx, cy, 1.7), (size[0], size[1], 3.4), low)
        B.box((cx, cy, 3.4 + (H - 3.4) / 2), (size[0], size[1], H - 3.4), wall)
        objs = []
        if extra:
            objs = extra(B) or []
        cutaway(B.build() + objs, p, n)

    def back(B):                                         # chalkboard wall, faces +y
        y = Y0 + 0.02
        B.box((-1.0, y + 0.12, 6.0), (17.0, 0.25, 6.0), wood)                 # frame
        B.box((-1.0, y + 0.26, 6.0), (16.2, 0.1, 5.3), board)
        B.box((-1.0, y + 0.55, 3.25), (16.4, 0.7, 0.18), wood)                # chalk tray
        for x in (-6.0, -5.4, 3.5):
            B.box((x, y + 0.55, 3.42), (0.45, 0.12, 0.12), mat("cr_chalk", chalk, 0.9))
        B.box((-8.0, y + 0.5, 3.42), (1.0, 0.45, 0.25), mat("cr_eraser", "#334155", 0.8))
        # alphabet strip above the board
        for i in range(13):
            B.box((-8.8 + i * 1.3, y + 0.15, 9.6), (1.1, 0.06, 0.9), pcols[i % len(pcols)])
        # posters on the far right of the back wall
        B.box((15.0, y + 0.1, 6.5), (3.0, 0.08, 3.8), pcols[4])
        B.box((15.0, y + 0.16, 7.4), (2.2, 0.04, 0.9), trim)
        B.box((-15.0, y + 0.1, 6.5), (3.0, 0.08, 3.8), pcols[1])
        B.box((-15.0, y + 0.16, 5.6), (2.2, 0.04, 1.4), trim)
        # clock: white face, dark rim, 12 tick marks; hands are separate (animated) objects
        cx, cz = 10.5, 8.4
        _disk_y(B, cx, y + 0.42, cz, 1.25, 0.4, dark)
        _disk_y(B, cx, y + 0.47, cz, 1.08, 0.1, mat("cr_clockface", "#ffffff", 0.35))
        for k in range(12):
            a = 2 * math.pi * k / 12
            B.box((cx + 0.9 * math.cos(a), y + 0.5, cz + 0.9 * math.sin(a)), (0.1, 0.04, 0.22 if k % 3 else 0.32),
                  dark, yaw=0)
        objs = []
        hy = y + 0.52
        hr = _hand("cr_hour", (cx, hy, cz), 0.55, 0.14, dark)
        hr.rotation_euler = (0.0, math.radians(-100), 0.0)
        mn = _hand("cr_minute", (cx, hy + 0.03, cz), 0.85, 0.1, dark)
        _tick(mn, -10.0, 0.1)                                                  # creeps with every tick
        sc = _hand("cr_second", (cx, hy + 0.06, cz), 0.95, 0.05, red)
        _tick(sc, 0.0, 6.0)                                                    # 6 deg per second: tick, tick
        objs += [hr, mn, sc]
        # chalk writing on the board (faces +y)
        tz = y + 0.33
        objs.append(K.text("FINAL EXAM", (-1.0, tz, 7.4), 1.25, chalk, extrude=0.02))
        objs.append(K.text("50 QUESTIONS", (-1.0, tz, 5.9), 0.75, chalk, extrude=0.02))
        objs.append(K.text("7 x 8 = ?", (-6.2, tz, 4.4), 0.55, "#fde68a", extrude=0.02))
        objs.append(K.text("NO TALKING", (4.4, tz, 4.4), 0.55, "#fca5a5", extrude=0.02))
        return objs

    def front(B):                                        # behind the default camera, faces -y
        y = Y1 - 0.02
        B.box((0.0, y - 0.12, 6.0), (12.0, 0.2, 4.6), wood)
        B.box((0.0, y - 0.22, 6.0), (11.4, 0.08, 4.1), mat("cr_cork", "#d29a5c", 0.85))
        for k in range(10):
            B.box((rng.uniform(-5, 5), y - 0.3, rng.uniform(4.6, 7.4)), (rng.uniform(0.8, 1.3), 0.04,
                  rng.uniform(0.9, 1.3)), rng.choice(pcols))
        for x in (-12.0, 12.0):
            B.box((x, y - 0.1, 6.5), (3.4, 0.08, 4.0), rng.choice(pcols))
        return []

    def left(B):                                         # windows on x = X0, face +x
        x = X0 + 0.02
        for wy in (-7.5, -0.5, 6.5):
            B.box((x + 0.1, wy, 6.6), (0.2, 5.0, 4.6), trim)
            B.box((x + 0.22, wy, 6.6), (0.1, 4.4, 4.0), sky)
            B.box((x + 0.3, wy, 6.6), (0.1, 0.2, 4.0), trim)
            B.box((x + 0.3, wy, 6.6), (0.1, 4.4, 0.2), trim)
            B.box((x + 0.5, wy, 4.25), (0.8, 5.2, 0.2), trim)                  # sill
        B.box((x + 0.8, 2.8, 4.65), (0.6, 0.6, 0.6), mat("cr_pot", "#c2410c", 0.7))   # a plant on the sill
        B.box((x + 0.8, 2.8, 5.4), (0.9, 0.9, 1.0), mat("cr_leaf", "#22c55e", 0.7))
        return []

    def right(B):                                        # door + cubbies on x = X1, face -x
        x = X1 - 0.02
        B.box((x - 0.15, 6.5, 4.0), (0.3, 3.8, 8.0), wood)                    # door
        B.box((x - 0.32, 6.5, 5.8), (0.06, 1.6, 2.0), sky)
        B.box((x - 0.35, 5.0, 4.0), (0.2, 0.4, 0.2), mat("cr_knob", "#facc15", 0.3))
        for r in range(2):                                                       # cubbies
            for c in range(4):
                B.box((x - 0.9, -6.0 + c * 2.2, 1.0 + r * 1.9), (1.6, 2.0, 1.7), wood)
                B.box((x - 1.72, -6.0 + c * 2.2, 1.0 + r * 1.9), (0.06, 1.6, 1.3), rng.choice(pcols))
        B.box((x - 0.1, -3.0, 7.3), (0.08, 4.0, 2.4), pcols[2])                 # A+ poster
        return [K.text("A+", (x - 0.2, -3.0, 7.3), 1.4, "#ffffff", rot=(math.radians(90), 0, math.radians(-90)),
                       extrude=0.03)]

    wall_group("cr_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("cr_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0), front)
    wall_group("cr_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0 + 1.2, 0, 0), (1, 0, 0), left)
    wall_group("cr_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1 - 2.2, 0, 0), (-1, 0, 0), right)

    # teacher's desk: front-right of the board, faces the class (+y)
    T = Batch("cr_tdesk")
    tx, ty = 10.5, -8.5
    T.box((tx, ty, 3.0), (6.4, 3.0, 0.3), wood)
    T.box((tx, ty - 0.2, 1.45), (6.2, 2.4, 2.9), mat("cr_tdesk_body", "#8b5a2b", 0.6))
    for i in range(4):
        T.box((tx - 1.6, ty + 0.1, 3.2 + i * 0.07), (1.6, 2.0, 0.05), mat("cr_paper", "#f8fafc", 0.8))
    T.box((tx + 1.8, ty + 0.3, 3.55), (0.6, 0.6, 0.6), red)                    # apple
    T.box((tx + 1.8, ty + 0.3, 3.95), (0.08, 0.08, 0.25), mat("cr_stem", "#5b3a1a", 0.7))
    T.box((tx + 1.95, ty + 0.3, 3.95), (0.25, 0.08, 0.15), mat("cr_appleleaf", "#22c55e", 0.6))
    T.box((tx + 0.4, ty - 0.2, 3.35), (0.8, 0.6, 0.4), pcols[3])                 # mug of pens
    occluder(T.build())

    # student desks
    top, metal = mat("cr_desktop", "#e9c48a", 0.5), mat("cr_metal", "#94a3b8", 0.3)
    seats = [mat("cr_seat%d" % i, c, 0.5) for i, c in enumerate(("#3b82f6", "#22c55e", "#f97316", "#a855f7"))]
    paper = mat("cr_testpaper", "#ffffff", 0.8)
    ink = [mat("cr_ink", "#475569", 0.8), mat("cr_book1", "#ef4444", 0.7), mat("cr_book2", "#2563eb", 0.7),
           mat("cr_book3", "#16a34a", 0.7)]
    k = 0
    for (x, y) in ((-13.0, -4.0), (-7.5, -4.0), (7.5, -4.0), (13.0, -4.0), (-13.0, -8.5), (-7.5, -8.5),
                   (-2.0, -8.5)):
        _desk("cr_desk%d" % k, x, y, rng, top, metal, seats[k % 4], paper, ink, chair_side=1)
        k += 1
    for (x, y) in ((-13.0, 7.5), (-7.5, 7.5), (7.5, 7.5), (13.0, 7.5)):
        _desk("cr_desk%d" % k, x, y, rng, top, metal, seats[k % 4], paper, ink, chair_side=1, occ=True)
        k += 1

    # ceiling + lights
    C = Batch("cr_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 80, Y1 - Y0 + 80, 0.4), mat("cr_ceiling", "#f4f4f6", 0.8))
    panel = emit_mat("cr_panel", "#fffaf0", 3.0)
    for px in (-9.0, 0.0, 9.0):
        for py in (-6.0, 4.0):
            C.box((px, py, H - 0.05), (5.0, 2.0, 0.1), panel)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, -2.0, H - 0.4), (14.0, 10.0), 1100.0, "#fff4e6", shadow=True)
    K.area_light((0, 6.0, H - 0.4), (14.0, 6.0), 450.0, "#fff4e6", shadow=False)
    S.point((-14.0, 0.0, 7.0), "#dbeafe", 150.0, 1.5)                          # window spill
