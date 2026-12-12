import math
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import plan_story  # noqa: E402
import walk as W  # noqa: E402
import jump as J  # noqa: E402
import act as A  # noqa: E402
import propinfo  # noqa: E402

# ------------------------------------------------------------------ clip-local extension: riding a skateboard
# plan.json beat key "skate": [{"who": "kai", "at": "w0", "board": [x, y] (where the board lies; default: under
# him), "path": [["w2", x, y], ["w4", x, y], ...] (glide through these points, arriving at each time),
# "push": ["w0", "w2"] (kick-push leg window), "stop": true (last leg brakes: lean back, skid), "on": true (already
# standing on the board at the beat start, no hop-on), "off": "w5" (hop off forward)}]
# The rider hops onto the board (z 0.42 = deck top), glides with arms out for balance, leans into turns. The board
# prop follows the rider's root exactly. Works with the plan's shots ("follow": true tracks the glide).

DECK = 0.42


def _skate(S, a, at, sk, dur):
    t_on = at(sk.get("at", 0.0))
    x0, y0 = a.value("root.x", t_on), a.value("root.y", t_on)
    bx, by = sk.get("board", [x0, y0])
    pts = [(at(p[0]), float(p[1]), float(p[2])) for p in sk.get("path", [])]
    first = pts[0] if pts else None
    yaw_b = a.value("root.yaw", t_on)
    if first:
        yaw_b = W._heading(bx, by, first[1], first[2])
    yaw_b = W._near(yaw_b, a.value("root.yaw", t_on))
    if sk.get("on"):                       # already on the board
        J._zkey(a, -1.0, DECK, "linear")
        J._zkey(a, 0.0, DECK, "linear")
        t_land = t_on
        a.move(0.0, 0.01, {"root.yaw": yaw_b}, ease="linear")
    else:                                  # hop onto it
        t_land = t_on + 0.3
        J._zkey(a, t_on, 0.0, "smooth")
        J._zkey(a, t_on + 0.14, DECK + 0.6, "out")
        J._zkey(a, t_land, DECK, "in")
        a.event(t_on + 0.05, "takeoff", small=True)
        a.event(t_land, "land", heavy=0.4)
        a.move(t_on, 0.28, {"root.x": bx, "root.y": by, "root.yaw": yaw_b}, ease="smooth")
    # balance pose: arms out, knees soft, slight crouch
    A.pose(a, t_on + 0.05, {"larm.raise": 62, "rarm.raise": 62, "larm.swing": 8, "rarm.swing": -4,
                            "torso.pitch": 7, "head.nod": -4, "lleg.swing": 10, "rleg.swing": -8},
           face=sk.get("face", "joy"))
    # glide
    t, cx, cy, cyaw = t_land, bx, by, yaw_b
    for k, (ta, xa, ya) in enumerate(pts):
        ta = max(ta, t + 0.15)
        last = k == len(pts) - 1
        hd = W._near(W._heading(cx, cy, xa, ya), cyaw)
        a.move(t, min(0.3, ta - t), {"root.yaw": hd}, ease="smooth")
        ease = "out" if (last and sk.get("stop")) else ("smooth" if len(pts) == 1 else "linear")
        a.move(t, ta - t, {"root.x": xa, "root.y": ya}, ease=ease)
        t, cx, cy, cyaw = ta, xa, ya, hd
    t_end = t
    if pts:
        S.effect(t_land + 0.05, "sfx", name="whoosh", gain=0.35)
    if sk.get("stop") and pts:             # brake: lean back, arms up, skid dust
        tb = max(t_land, t_end - 0.35)
        A.pose(a, tb, {"torso.pitch": -16, "head.nod": 6, "larm.raise": 80, "rarm.raise": 80,
                       "lleg.swing": 18, "rleg.swing": -18}, face=sk.get("stop_face", "shock"))
        A.pose(a, t_end + 0.35, {"torso.pitch": 0, "head.nod": 0, "larm.raise": 45, "rarm.raise": 45,
                                  "lleg.swing": 6, "rleg.swing": -6}, face="grin")
        S.effect(tb, "sfx", name="ui_scratch", gain=0.5)
        S.effect(t_end - 0.1, "dust", pos=(cx, cy, 0.0), n=7, spread=1.4, size=0.4)
    t_off = at(sk["off"]) if "off" in sk else None
    if t_off is not None:                  # hop off forward
        fy = math.radians(cyaw)
        J._zkey(a, t_off, DECK, "smooth")
        J._zkey(a, t_off + 0.14, DECK + 0.5, "out")
        J._zkey(a, t_off + 0.3, 0.0, "in")
        a.move(t_off, 0.3, {"root.x": cx - math.sin(fy) * 1.8, "root.y": cy + math.cos(fy) * 1.8}, ease="smooth")
        a.event(t_off + 0.3, "land", heavy=0.4)
        A.pose(a, t_off + 0.3, {"larm.raise": 0, "rarm.raise": 0, "larm.swing": 0, "rarm.swing": 0,
                                "torso.pitch": 0, "lleg.swing": 0, "rleg.swing": 0})
    else:
        J._zkey(a, dur + 1.0, DECK, "linear")
    ollies = [at(o) for o in sk.get("ollie", [])]
    for to in ollies:                      # ollie: rider and board pop up together (the board spins with "flip")
        J._zkey(a, to, DECK, "smooth")
        J._zkey(a, to + 0.2, DECK + 1.5, "out")
        J._zkey(a, to + 0.24, DECK + 1.45, "smooth")
        J._zkey(a, to + 0.45, DECK, "in")
        a.event(to, "takeoff", small=True)
        a.event(to + 0.45, "land", heavy=0.5)
        A.pose(a, to - 0.05, {"lleg.swing": 35, "rleg.swing": -25, "torso.pitch": 12, "larm.raise": 75,
                              "rarm.raise": 75}, face="joy")
        A.pose(a, to + 0.45, {"lleg.swing": 10, "rleg.swing": -8, "torso.pitch": 7, "larm.raise": 62,
                              "rarm.raise": 62})
        S.effect(to + 0.45, "sfx", name="wood_knock", gain=0.5)
    # kick-push: the back leg sweeps the floor
    if sk.get("push"):
        p0, p1 = at(sk["push"][0]), at(sk["push"][1])

        @a.layer
        def _push(actor, tt):
            if tt < p0 or tt > p1:
                return {}
            u = (tt - p0) / 0.5
            k = math.sin(2 * math.pi * u)
            env = min(1.0, (tt - p0) / 0.1, (p1 - tt) / 0.1)
            return {"rleg.swing": env * (-34 * max(0.0, k) + 10 * min(0.0, k)), "root.z": -env * 0.12 * abs(k),
                    "torso.pitch": env * 6}
    # lean into turns (yaw rate -> roll)

    @a.layer
    def _lean(actor, tt):
        if tt < t_land or (t_off is not None and tt > t_off):
            return {}
        r = (actor.value("root.yaw", tt + 0.04) - actor.value("root.yaw", tt - 0.04)) / 0.08
        return {"torso.roll": max(-16.0, min(16.0, -0.12 * r))}
    # the board: lies at (bx, by) until he lands on it, then rides under his feet
    keys, n = [], int(dur * 12) + 2
    for i in range(n):
        tt = i / 12.0
        if tt < t_land:
            keys.append((tt, bx, by, yaw_b, 0.0, 0.0))
        elif t_off is not None and tt > t_off + 0.1:
            keys.append((tt, keys[-1][1], keys[-1][2], keys[-1][3], 0.0, 0.0))
        else:
            z, spin = 0.0, 0.0
            for to in ollies:
                if to <= tt <= to + 0.45:
                    z = max(0.0, J._zch(a).sample(tt) - DECK)
                    if sk.get("flip"):
                        spin = 360.0 * (tt - to) / 0.45
            keys.append((tt, a.value("root.x", tt), a.value("root.y", tt), a.value("root.yaw", tt) + spin, z, 0.0))
    S.props.append(dict(kind="lib", prop="skateboard", name=sk.get("name", "skateboard"), said=False,
                        pos=(bx, by, 0.0), yaw=yaw_b, scale=1.0, size=propinfo.size("skateboard"), path=keys))


_orig_followers = plan_story.add_followers


def _followers_and_skates(S, b, at, actors, cast, seed):
    for sk in b.get("skate", []):
        _skate(S, actors[sk["who"]], at, sk, S.duration)
    _orig_followers(S, b, at, actors, cast, seed)


plan_story.add_followers = _followers_and_skates

FPS, SEGMENTS, frames_of, build = plan_story.load(os.path.dirname(os.path.abspath(__file__)))
