"""Generates bounce/clips/naughty_float/plan.json (naughty_float staging)."""
import json
import os

CLIP = "/home/user/VideosIA/town-story/bounce/clips/naughty_float"
NIGHT = "night"

beats = []


def B(text, set_, place=None, do=None, **kw):
    place = {k: [v[0], v[1], -v[2]] + v[3:] for k, v in (place or {}).items()}   # authored with +yaw = turn toward +x
    b = {"text": text, "set": set_, "place": place, "do": do or []}
    b.update(kw)
    beats.append(b)


def D(who, verb, at=0, **kw):
    d = {"who": who, "do": verb, "at": at}
    d.update(kw)
    return d


def shot(at, on, size="medium", height="chest", az=0, **kw):
    s = {"at": at, "on": on, "size": size, "height": height, "az": az}
    if isinstance(on, list):
        s["world_az"] = True
    s.update(kw)
    return s


JAR = {"prop": "cookie_jar", "name": "cookie jar", "on": "dining_table", "x": -1.5}

# 0 hook: a kid caught with a cookie shoots up off the floor and bonks the ceiling
B("In this town, every naughty thing you do makes you float higher.", "dining_room",
  {"theo": [-1.2, 0.5, 10], "mia": [3.4, 1.0, -25], "mom": [-6.5, 2.0, 40]},
  [D("theo", "hold", 0, item="cookie", arm="down"),
   D("theo", "face", 0, face="shock"),
   D("theo", "fly", 0, h=3.2, dur=0.45),
   D("mom", "shock", "w2"),
   D("theo", "face", "w6", face="sus"),
   D("theo", "fly", "w9", h=5.4, dur=0.4),
   D("theo", "face", "w10", face="pain"),
   D("mia", "face", "w10", face="joy")],
  flying={"mia": 2.0}, props=[JAR], life=[0, 1],
  sfx=[["sparkle", 0, 0.6], ["thud", "w10", 0.6]],
  shots=[shot(0, "theo", "medium", "chest", 15, pose_at=0.45, move="push", amount=0.45),
         shot("w3", ["theo", "mom"], "medium", "chest", -30),
         shot("w8", ["theo", "mia"], "medium", "chest", 30, pose_at="w11")])

# 1 steal a cookie -> feet leave the ground
B("Steal a cookie, and your feet leave the ground.", "dining_room",
  {"kai": [-1.4, -1.6, 10]},
  [D("kai", "face", 0, face="smug"),
   D("kai", "hold", "w1", item="cookie"),
   D("kai", "fly", "w6", h=2.4, dur=0.8),
   D("kai", "face", "w6", face="shock")],
  props=[JAR], life=[0, 0],
  shots=[shot(0, ["kai", "prop:cookie jar"], "medium", "chest", 20),
         shot("w5", "kai", "medium", "ground", -25, pose_at="w8")])

# 2 lie to mom -> bump the ceiling
B("Lie to your mom, and you bump the ceiling.", "bedroom",
  {"ben": [-1.6, -0.5, 35], "mom": [2.6, 0.5, -35]},
  [D("ben", "face", 0, face="sus"),
   D("mom", "pose", 0, pose="hips", face="angry", keep=True),
   D("ben", "nod", "w1"),
   D("ben", "fly", "w5", h=4.5, dur=0.35),
   D("ben", "face", "w6", face="pain"),
   D("mom", "shock", "w6")],
  life=[0, 0], sfx=[["thud", "w6", 0.8]],
  shots=[shot(0, ["ben", "mom"], "medium", "chest", 0),
         shot("w5", "ben", "medium", "ground", 20, pose_at="w7")])

# 3 Santa takes the highest kid to the North Pole
B("And on Christmas Eve, Santa takes the highest kid to the North Pole.", "north_pole",
  {"santa": [2.8, 0.0, -30], "dex": [-2.4, 0.5, 25], "pip": [-8.5, -2.0, 30], "holly": [8.5, -2.0, -30]},
  [D("dex", "face", 0, face="worried"),
   D("santa", "wave", "w1"),
   D("santa", "point", "w5", xy=[-2.4, 0.5], face="happy"),
   D("dex", "land", "w7", dur=0.9),
   D("dex", "face", "w8", face="cry")],
  flying={"dex": 4.5}, life=[2, 1],
  shots=[shot(0, ["santa", "dex"], "wide", "chest", 0),
         shot("w5", "dex", "medium", "ground", 20, pose_at="w5"),
         shot("w9", ["santa", "dex"], "medium", "chest", -15)])

# 4 Forever.
B("Forever.", "north_pole",
  {"dex": [-1.6, 0.5, 15], "santa": [1.8, 0.0, -20]},
  [D("dex", "face", 0, face="sob"), D("santa", "nod", 0)],
  life=[2, 0],
  shots=[shot(0, "dex", "close", "chest", 10)])

# 5 I'm Leo, the highest kid in town
B("I'm Leo, and I'm the highest kid in town.", "driveway",
  {"leo": [0.0, 4.0, 0], "kai": [-4.6, 5.5, 20], "lily": [4.6, 5.5, -20], "nora": [2.4, 9.0, -15]},
  [D("leo", "wave", 0, face="blushing"),
   D("kai", "face", 0, face="smug"),
   D("lily", "face", 0, face="happy"),
   D("leo", "fly", "w5", h=7.0, dur=0.6),
   D("leo", "face", "w6", face="worried")],
  flying={"leo": 5.5, "kai": 1.0, "lily": 2.2}, life=[3, 1],
  shots=[shot(0, "leo", "medium", "chest", 15),
         shot("w5", ["leo", "kai", "lily", "nora"], "wide", "ground", 0)])

# 6 Not because I'm bad.
B("Not because I'm bad.", "driveway",
  {"leo": [0.0, 4.0, 0]},
  [D("leo", "face", 0, face="worried"),
   D("leo", "look", 0, turn=-22),
   D("leo", "look", "w1", turn=22),
   D("leo", "look", "w3", turn=0)],
  flying={"leo": 7.0}, life=[3, 1],
  shots=[shot(0, "leo", "close", "chest", -10)])

# 7 Jax keeps framing me
B("Because Jax keeps framing me.", "driveway",
  {"leo": [-1.5, 3.0, 0], "jax": [7.0, 7.0, -60]},
  [D("jax", "walk", 0, to=[3.0, 5.5]),
   D("jax", "face", "w1", face="smug"),
   D("jax", "point", "w3", xy=[-1.5, 3.0], face="evil"),
   D("leo", "face", "w3", face="angry")],
  flying={"leo": 7.0}, life=[3, 1],
  shots=[shot(0, "jax", "medium", "chest", 20, follow=True),
         shot("w3", ["jax", "leo"], "wide", "ground", 55)])

# 8 He broke the lamp.
B("He broke the lamp.", "dining_room",
  {"jax": [2.2, 1.0, -30], "leo": [-3.4, 1.5, 25]},
  [D("jax", "face", 0, face="evil"),
   D("jax", "pose", "w1", pose="hold_forward"),
   D("leo", "shock", "w2")],
  props=[{"prop": "lamp", "name": "lamp", "pos": [0.4, -0.6, 0], "hide": "w2"},
         {"prop": "lamp_broken", "name": "broken lamp", "pos": [0.4, -0.6, 0], "yaw": 25, "show": "w2"}],
  life=[0, 0], sfx=[["plate", "w2", 0.8]],
  shots=[shot(0, ["jax", "prop:lamp"], "medium", "chest", 15),
         shot("w2", ["leo", "prop:broken lamp"], "medium", "chest", -20)])

# 9 I floated up.
B("I floated up.", "dining_room",
  {"leo": [-3.4, 1.5, 25], "jax": [2.2, 1.0, -30], "mom": [6.5, 2.5, -60]},
  [D("leo", "fly", "w1", h=2.6, dur=0.7),
   D("leo", "face", "w1", face="worried"),
   D("jax", "point", 0, xy=[-3.4, 1.5], face="smug"),
   D("mom", "face", "w1", face="angry")],
  props=[{"prop": "lamp_broken", "name": "broken lamp", "pos": [0.4, -0.6, 0], "yaw": 25}],
  life=[0, 0], sfx=[["rise", "w1", 0.5]],
  shots=[shot(0, "leo", "medium", "ground", 15, pose_at="w2")])

# 10 He ate the cookies.
B("He ate the cookies.", "dining_room",
  {"jax": [-1.0, -1.4, 10], "leo": [4.0, 1.5, -35]},
  [D("jax", "eat", 0, item="cookie", face="happy"),
   D("leo", "face", "w2", face="angry")],
  flying={"leo": 2.6}, props=[dict(JAR, x=-2.5)], life=[0, 0],
  shots=[shot(0, ["jax", "prop:cookie jar"], "medium", "chest", 15),
         shot("w2", ["jax", "leo"], "medium", "chest", -20)])

# 11 I floated up again.
B("I floated up again.", "dining_room",
  {"leo": [2.5, 1.5, -15], "mom": [-4.0, 2.0, 35]},
  [D("leo", "hold", 0, item="cookie", arm="down"),
   D("mom", "shock", "w1"),
   D("leo", "fly", "w2", h=4.6, dur=0.6),
   D("leo", "face", "w2", face="worried")],
  flying={"leo": 2.6}, props=[JAR], life=[0, 0], sfx=[["rise", "w2", 0.5]],
  shots=[shot(0, ["leo", "mom"], "medium", "chest", 0),
         shot("w2", "leo", "medium", "ground", -15, pose_at="w3")])

# 12 He lied to Mom.
B("He lied to Mom.", "dining_room",
  {"jax": [-1.2, 2.0, 35], "mom": [3.0, 1.5, -45], "leo": [-5.5, -0.5, 30]},
  [D("jax", "face", 0, face="sus"),
   D("jax", "point", "w1", xy=[-5.5, -0.5]),
   D("mom", "face", "w2", face="angry"),
   D("mom", "look", "w2", turn=-30)],
  flying={"leo": 4.6}, life=[0, 0],
  shots=[shot(0, ["jax", "mom"], "medium", "chest", 0)])

# 13 Up again.
B("Up again.", "dining_room",
  {"leo": [-5.5, -0.5, 30]},
  [D("leo", "fly", 0, h=5.6, dur=0.3),
   D("leo", "face", "w1", face="pain")],
  flying={"leo": 4.6}, life=[0, 0], sfx=[["thud", "w1", 0.7]],
  shots=[shot(0, "leo", "medium", "ground", 15, pose_at="w1")])

# 14 Nora pulls me down by my shoe
B("My best friend Nora had to pull me back down.", "driveway",
  {"leo": [-1.0, 4.0, 15], "nora": [1.6, 4.6, -20]},
  [D("leo", "face", 0, face="worried"),
   D("nora", "face", 0, face="happy"),
   D("nora", "jump", "w4", height=2.0),
   D("nora", "pose", "w5", pose="both_arms_up", keep=True, face="angry"),
   D("leo", "fly", "w6", h=0.8, dur=1.1),
   D("leo", "face", "w9", face="happy")],
  flying={"leo": 4.0}, contacts=[["nora", "leo", "w0-1", "end"]], life=[3, 1],
  shots=[shot(0, ["leo", "nora"], "medium", "chest", 10),
         shot("w6", ["leo", "nora"], "medium", "ground", -20, pose_at="w9")])

# 15 one rule nobody remembers
B("But there's one rule nobody remembers.", "baseplate",
  {"kai": [-4.8, 0.5, 20], "lily": [0.0, 1.5, 0], "ben": [4.8, 0.5, -20]},
  [D("lily", "pose", "w4", pose="shrug", face="worried"),
   D("kai", "pose", "w4", pose="shrug", face="sus"),
   D("ben", "pose", "w4", pose="think", face="worried")],
  signs=[{"text": "RULE #2", "pos": [0, 0.5, 7.6], "show": "w2", "color": "#facc15", "size": 1.2}],
  life=[2, 1],
  shots=[shot(0, ["kai", "lily", "ben"], "wide", "chest", 0)])

# 16 a hug pulls you down one foot
B("A hug pulls you down one foot.", "baseplate",
  {"kai": [-1.0, 1.0, 40], "mia": [1.0, 1.0, -40]},
  [D("mia", "hug", "w1", to="kai", face="happy"),
   D("kai", "fly", "w4", h=1.8, dur=0.5),
   D("kai", "face", "w4", face="shock")],
  flying={"kai": 3.0}, contacts=[["kai", "mia", "w0-1", "end"]],
  signs=[{"text": "-1 FOOT", "pos": [0, 1.0, 8.2], "show": "w5", "color": "#4ade80", "size": 1.1}],
  life=[2, 1],
  shots=[shot(0, ["kai", "mia"], "medium", "chest", 0),
         shot("w4", ["kai", "mia"], "medium", "ground", 25, pose_at="w6")])

# 17 nobody hugs in this town
B("And nobody hugs in this town.", "school_front",
  {"lily": [-2.0, 1.0, 50], "ben": [2.0, 1.0, -50]},
  [D("lily", "pose", "w1", pose="hold_forward", face="happy", keep=True),
   D("ben", "backwards", "w2", dist=3.0, dur=1.0),
   D("ben", "face", "w2", face="scream")],
  life=[3, 1],
  shots=[shot(0, ["lily", "ben"], "medium", "chest", 0)])

# 18 way too embarrassing
B("Way too embarrassing.", "school_front",
  {"ben": [3.0, 1.0, -20], "lily": [-2.0, 1.0, 40]},
  [D("ben", "pose", 0, pose="cover", face="blushing", keep=True),
   D("lily", "face", 0, face="sad")],
  life=[2, 0],
  shots=[shot(0, "ben", "close", "chest", 0)])

# 19 Christmas Eve
B("Then came Christmas Eve.", "driveway",
  {"leo": [-2.0, 4.0, 10], "nora": [-6.0, 5.5, 25], "mom": [3.2, 4.0, -20]},
  [D("leo", "look", "w1", nod=-25),
   D("leo", "face", "w1", face="worried"),
   D("mom", "face", 0, face="happy"),
   D("nora", "face", 0, face="happy")],
  flying={"leo": 0.8}, look=NIGHT, life=[0, 0],
  signs=[{"text": "DEC 24", "pos": [0, 2.0, 11.0], "show": "w2", "color": "#f87171", "size": 1.3}],
  shots=[shot(0, ["leo", "nora", "mom"], "wide", "chest", 0)])

# 20 Santa dropped out of the sky onto our street
B("Santa dropped out of the sky, right onto our street.", "driveway",
  {"santa": [1.0, 9.0, 0], "leo": [-4.0, 3.0, 25], "nora": [-8.8, 4.0, 30], "mom": [5.0, 2.5, -25]},
  [D("santa", "drop", "w6", height=24.0, time=1.6, face="shock"),
   D("leo", "shock", "w1"),
   D("mom", "shock", "w2"),
   D("nora", "face", "w2", face="shock"),
   D("santa", "get_up", "w9")],
  flying={"leo": 0.8}, look=NIGHT, life=[0, 0], sfx=[["whoosh", "w3", 0.6]],
  shots=[shot(0, ["leo", "nora", "mom"], "medium", "chest", 0),
         shot("w6-0.3", "santa", "wide", "ground", 25, pose_at="w7", kick="w6")])

# 21 And I started to rise.
B("And I started to rise.", "driveway",
  {"leo": [-1.0, 4.0, 10], "mom": [3.4, 4.6, -30], "santa": [6.0, 10.0, -60]},
  [D("leo", "fly", "w3", h=3.4, dur=1.2),
   D("leo", "face", "w2", face="terror"),
   D("mom", "shock", "w3"),
   D("santa", "face", 0, face="happy")],
  flying={"leo": 0.8}, look=NIGHT, life=[0, 0], sfx=[["rise", "w3", 0.6]],
  shots=[shot(0, ["leo", "mom"], "medium", "ground", 10, pose_at="w4")])

# 22 Mom grabbed my leg.
B("Mom grabbed my leg.", "driveway",
  {"leo": [-1.0, 4.0, 10], "mom": [1.0, 4.6, -20]},
  [D("mom", "hop", 0),
   D("mom", "pose", "w1", pose="both_arms_up", keep=True, face="terror"),
   D("leo", "face", 0, face="terror")],
  flying={"leo": 3.4}, contacts=[["mom", "leo", "w0-1", "end"]], look=NIGHT, life=[0, 0],
  shots=[shot(0, ["leo", "mom"], "medium", "chest", 15)])

# 23 Her feet left the ground too.
B("Her feet left the ground too.", "driveway",
  {"leo": [-1.0, 4.0, 10], "mom": [1.0, 4.6, -20]},
  [D("mom", "pose", 0, pose="both_arms_up", keep=True, face="terror"),
   D("leo", "fly", "w1", h=6.6, dur=1.0),
   D("mom", "fly", "w1", h=3.2, dur=1.0),
   D("leo", "face", 0, face="terror")],
  flying={"leo": 3.4}, contacts=[["mom", "leo", "w0-1", "end"]], look=NIGHT, life=[0, 0],
  shots=[shot(0, ["leo", "mom"], "medium", "ground", -15, pose_at="w3")])

# 24 Nora jumped and grabbed Mom.
B("Nora jumped and grabbed Mom.", "driveway",
  {"leo": [-1.6, 4.0, 10], "mom": [0.6, 4.4, -10], "nora": [2.8, 4.8, -20]},
  [D("mom", "pose", 0, pose="both_arms_up", keep=True, face="terror"),
   D("nora", "jump", "w0", height=2.5),
   D("nora", "pose", "w2", pose="both_arms_up", keep=True, face="angry"),
   D("nora", "fly", "w3", h=1.0, dur=0.5),
   D("leo", "face", 0, face="terror")],
  flying={"leo": 6.6, "mom": 3.2}, contacts=[["mom", "leo", "w0-1", "end"], ["nora", "mom", "w0-1", "end"]],
  look=NIGHT, life=[0, 0],
  shots=[shot(0, ["nora", "mom"], "medium", "chest", 10, pose_at="w2")])

# 25 all three of us floating
TRIO = {"leo": [-1.6, 4.0, 10], "mom": [0.6, 4.4, -10], "nora": [2.8, 4.8, -20]}
TRIO_DO = [D("mom", "pose", 0, pose="both_arms_up", keep=True, face="terror"),
           D("nora", "pose", 0, pose="both_arms_up", keep=True, face="worried"),
           D("leo", "face", 0, face="terror")]
TRIO_C = [["mom", "leo", "w0-1", "end"], ["nora", "mom", "w0-1", "end"]]


def trio(text, h0, h1, at, dur, shots, extra=None, **kw):
    hs = lambda h: {"leo": h, "mom": h - 3.4, "nora": h - 5.6}  # noqa: E731
    do = list(TRIO_DO) + [D(n, "fly", at, h=v, dur=dur) for n, v in hs(h1).items()] + (extra or [])
    B(text, "driveway", dict(TRIO), do, flying=hs(h0), contacts=TRIO_C, look=NIGHT, life=[0, 0],
      shots=shots, **kw)


trio("Now all three of us were floating.", 6.6, 9.0, "w2", 1.4,
     [shot(0, ["leo", "mom", "nora"], "wide", "chest", 0, pose_at="w3")])
trio("Higher than the houses.", 9.0, 19.0, 0, 1.4,
     [shot(0, ["leo", "mom", "nora"], "medium", "ground", 20, follow=True)], sfx=[["rise", 0, 0.5]])
trio("Higher than the trees.", 19.0, 27.0, 0, 1.3,
     [shot(0, ["leo", "mom", "nora"], "medium", "ground", -25, follow=True)], sfx=[["rise", 0, 0.5]])

# 28 Santa pointed right at me.
B("Santa pointed right at me.", "driveway",
  {"santa": [2.0, 6.0, -10], "jax": [-6.0, 8.0, 20]},
  [D("santa", "point", "w1", xy=[-1.0, 4.0], face="happy"),
   D("jax", "face", 0, face="smug")],
  look=NIGHT, life=[0, 0],
  shots=[shot(0, "santa", "medium", "ground", 15)])

# 29 That's when I realized.
B("That's when I realized.", "driveway",
  {"leo": [-1.0, 4.0, 10]},
  [D("leo", "face", 0, face="terror"),
   D("leo", "pose", "w2", pose="think", face="shock")],
  flying={"leo": 12.0}, look=NIGHT, life=[0, 0], sfx=[["ding", "w3", 0.6]],
  shots=[shot(0, "leo", "close", "chest", 10)])

# 30a the hug rule again (Leo's idea)
B("If one hug pulls you down a foot,", "baseplate_night",
  {"kai": [-1.0, 1.0, 40], "mia": [1.0, 1.0, -40]},
  [D("mia", "hug", "w1", to="kai", face="happy"),
   D("kai", "fly", "w4", h=1.8, dur=0.5)],
  flying={"kai": 3.0}, contacts=[["kai", "mia", "w0-1", "end"]],
  signs=[{"text": "-1 FOOT", "pos": [0, 1.0, 8.2], "show": "w5", "color": "#4ade80", "size": 1.1}],
  life=[0, 0],
  shots=[shot(0, ["kai", "mia"], "medium", "chest", 10, pose_at="w5")])

# 30b the whole town could pull me home
B("the whole town could pull me home.", "driveway",
  {"mayor": [0.0, 10.0, 0], "leo": [-1.0, 4.0, 10]},
  [D("mayor", "face", 0, face="happy"),
   D("leo", "face", "w4", face="grin")],
  flying={"leo": 12.0}, look=NIGHT, life=[0, 0],
  followers=[{"leader": "mayor", "n": 18, "cols": 6, "gap": 3.6, "row": 3.6, "back": 3.0, "appear": "w1",
              "appear_step": 0.02}],
  shots=[shot(0, "mayor", "wide", "high", 0),
         shot("w4", "leo", "close", "chest", 10)])

# 31 So I yelled, everybody, hug!
B("So I yelled, everybody, hug!", "driveway",
  {"leo": [-1.0, 4.0, 10], "kai": [-2.6, 10.0, 40], "lily": [0.2, 10.0, -40]},
  [D("leo", "pose", "w1", pose="both_arms_up", face="scream"),
   D("lily", "hug", "w4", to="kai", face="happy")],
  flying={"leo": 12.0}, contacts=[["kai", "lily", "w0-1", "end"]], look=NIGHT, life=[0, 0],
  shots=[shot(0, "leo", "medium", "chest", 10),
         shot("w4-0.2", ["kai", "lily"], "medium", "chest", 0)])

# 32-34 the hug montage
B("The mailman hugged the mayor.", "driveway",
  {"fogg": [-1.0, 6.0, 40], "mayor": [1.0, 6.0, -40]},
  [D("fogg", "hold", 0, item="mailbag", arm="down"),
   D("fogg", "hug", "w2", to="mayor", face="happy")],
  contacts=[["fogg", "mayor", "w0-1", "end"]], look=NIGHT, life=[0, 2],
  shots=[shot(0, ["fogg", "mayor"], "medium", "chest", 0)])
B("The lunch lady hugged the principal.", "driveway",
  {"lunchlady": [-1.0, 6.0, 40], "principal": [1.0, 6.0, -40]},
  [D("lunchlady", "hold", 0, item="tray", until="w3"),
   D("lunchlady", "hug", "w3", to="principal", face="joy")],
  contacts=[["lunchlady", "principal", "w0-1", "end"]], look=NIGHT, life=[0, 2],
  shots=[shot(0, ["lunchlady", "principal"], "medium", "chest", 0)])
B("Grandma hugged everyone.", "driveway",
  {"grandma": [-1.0, 7.5, 0], "kai": [1.0, 7.5, -40], "fogg": [-5.6, 2.5, 40], "mayor": [-3.6, 2.5, -40],
   "lunchlady": [3.6, 2.5, 40], "principal": [5.6, 2.5, -40]},
  [D("fogg", "hug", 0, to="mayor", until="w2", face="happy"),
   D("lunchlady", "hug", 0, to="principal", face="joy"),
   D("grandma", "hug", "w1", to="kai", face="joy")],
  contacts=[["grandma", "kai", "w0-1", "end"], ["fogg", "mayor", "w0-1", "end"], ["lunchlady", "principal", "w0-1", "end"]],
  look=NIGHT, life=[0, 0],
  shots=[shot(0, ["grandma", "kai"], "medium", "chest", 0),
         shot("w2", ["fogg", "mayor", "grandma", "kai", "lunchlady", "principal"], "medium", "chest", 0)])

# 35 one by one, we sank back down
B("One by one, we floated back down.", "driveway",
  {"leo": [-1.6, 4.0, 10], "mom": [0.6, 4.4, -10], "nora": [2.8, 4.8, -20]},
  [D("nora", "land", "w1", dur=0.6), D("nora", "face", "w1", face="happy"),
   D("mom", "fly", "w0", h=3.0, dur=0.6), D("mom", "land", "w3", dur=0.6), D("mom", "face", "w3", face="happy"),
   D("leo", "fly", "w0", h=6.0, dur=0.6), D("leo", "fly", "w3", h=3.0, dur=0.6),
   D("leo", "land", "w5", dur=0.7), D("leo", "face", "w6", face="joy")],
  flying={"leo": 9.0, "mom": 5.6, "nora": 3.4},
  contacts=[["mom", "leo", "w0-1", "end"], ["nora", "mom", "w0-1", "end"]], look=NIGHT, life=[0, 0],

  sfx=[["boing", "w6", 0.5]],
  shots=[shot(0, ["leo", "mom", "nora"], "wide", "chest", 0, pose_at="w3"),
         shot("w5", ["leo", "mom", "nora"], "medium", "ground", 15, pose_at="w7")])

# 36 Jax didn't hug anybody
B("But Jax didn't hug anybody.", "driveway",
  {"jax": [0.0, 7.0, 0], "kai": [-6.2, 4.0, 40], "lily": [-3.6, 4.0, -40], "ben": [3.6, 4.0, 40],
   "zoe": [6.2, 4.0, -40]},
  [D("jax", "pose", 0, pose="arms_crossed", face="smug", keep=True),
   D("kai", "hug", 0, to="lily", face="happy"),
   D("ben", "hug", "w1", to="zoe", face="joy")],
  contacts=[["kai", "lily", "w0-1", "end"], ["ben", "zoe", "w0-1", "end"]], look=NIGHT, life=[0, 0],
  shots=[shot(0, ["jax", "kai", "lily", "ben", "zoe"], "wide", "chest", 0),
         shot("w3", "jax", "medium", "chest", 10)])

# 37 Way too embarrassing.
B("Way too embarrassing.", "driveway",
  {"jax": [0.0, 7.0, 0]},
  [D("jax", "pose", 0, pose="arms_crossed", face="sus", keep=True),
   D("jax", "look", "w1", turn=-25, nod=-10)],
  look=NIGHT, life=[0, 0],
  shots=[shot(0, "jax", "close", "chest", 10)])

# 38 His feet left the ground.
B("His feet left the ground.", "driveway",
  {"jax": [0.0, 7.0, 0]},
  [D("jax", "pose", 0, pose="arms_crossed", face="sus", keep=True),
   D("jax", "fly", "w2", h=3.0, dur=0.8),
   D("jax", "shock", "w3", face="terror")],
  look=NIGHT, life=[0, 0], sfx=[["rise", "w2", 0.6]],
  shots=[shot(0, "jax", "medium", "ground", 15, pose_at="w4")])

# 39 And Santa took him instead.
B("And Santa took him instead.", "driveway",
  {"jax": [-1.4, 7.0, 30], "santa": [2.0, 6.0, -40]},
  [D("jax", "face", 0, face="terror"),
   D("jax", "land", 0, dur=0.4),
   D("santa", "scoop", "w2", target="jax", face="happy"),
   D("santa", "vanish", "w4+0.25"), D("jax", "vanish", "w4+0.25")],
  flying={"jax": 1.6}, look=NIGHT, life=[0, 0], sfx=[["sparkle", "w4+0.25", 0.7]],
  shots=[shot(0, ["jax", "santa"], "medium", "chest", 0)])

# 40 a card from the North Pole
B("Now every Christmas, Jax sends me a card from the North Pole.", "north_pole",
  {"jax": [-1.4, 0.5, 15], "santa": [3.0, -1.0, -20], "pip": [-7.5, -2.0, 30]},
  [D("jax", "face", 0, face="sad"),
   D("santa", "pose", 0, pose="hips", face="happy", keep=True),
   D("jax", "hold", "w4", item="nf_card"),
   D("jax", "face", "w5", face="teary")],
  life=[3, 1],
  shots=[shot(0, ["jax", "santa"], "wide", "chest", 0),
         shot("w5", "jax", "medium", "chest", 10)])

# 41 It says sorry.
B("It says sorry.", "driveway",
  {"leo": [0.0, 5.0, 0], "nora": [3.4, 5.5, -25]},
  [D("leo", "hold", 0, item="nf_card", face="happy"),
   D("nora", "face", 0, face="happy")],
  signs=[{"text": "SORRY", "pos": [-1.2, 8.0, 7.2], "show": "w2", "color": "#f87171", "size": 1.1}],
  life=[2, 1],
  shots=[shot(0, "leo", "medium", "chest", 0)])

# 42 And it floats.
B("And it floats.", "driveway",
  {"leo": [0.0, 5.0, 0], "nora": [3.4, 5.5, -25]},
  [D("leo", "hold", 0, item="nf_card", until="w2"),
   D("leo", "face", "w2", face="joy"),
   D("nora", "face", "w2", face="joy")],
  props=[{"prop": "nf_card", "name": "card", "pos": [-1.4, 7.0, 3.0], "show": "w2",
          "path": [["w2", -1.4, 7.0, 0, 3.0], ["w2+1.6", -1.0, 7.4, 20, 8.5]]}],
  life=[2, 1], sfx=[["sparkle", "w2", 0.6]],
  shots=[shot(0, "leo", "medium", "chest", 0),
         shot("w2", ["leo", "prop:card"], "medium", "chest", 0, pose_at="w2+1.0")])

plan = {"cast": {"leo": "red", "nora": "nora", "mom": "mom", "jax": "jax", "santa": "santa", "fogg": "fogg",
                 "mayor": "mayor", "lunchlady": "lunchlady", "principal": "principal", "grandma": "grandma",
                 "theo": "theo", "mia": "mia", "kai": "kai", "ben": "ben", "lily": "lily", "dex": "dex",
                 "zoe": "zoe", "pip": "pip", "holly": "holly"},
        "beats": beats}

# guard: same words, same order as the script
script = open(os.path.join(CLIP, "script.txt"), encoding="utf8").read().split()
mine = " ".join(b["text"] for b in beats).split()
assert script == mine, [(i, a, b) for i, (a, b) in enumerate(zip(script, mine)) if a != b][:3] or (len(script), len(mine))
json.dump(plan, open(os.path.join(CLIP, "plan.json"), "w", encoding="utf8"), indent=1)
print("beats", len(beats))
