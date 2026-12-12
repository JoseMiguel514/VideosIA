"""Generates bounce/clips/sinking_grades/plan.json (staging for "Bad Grades SINK")."""
import json
import os

CLIP = "/home/user/VideosIA/town-story/bounce/clips/sinking_grades"
KNEE, BELLY, CHEST, SHOULDER, CHIN, HEAD, GONE = 1.1, 2.3, 3.0, 3.5, 3.85, 3.95, 7.0
RED, ORANGE, GREEN, GOLD = "#ef4444", "#f97316", "#22c55e", "#facc15"
CR = "classroom"


def do(who, verb, at=0, **kw):
    d = {"who": who, "do": verb, "at": at}
    d.update(kw)
    return d


def shot(at, on, size="medium", height="chest", az=0, **kw):
    d = {"at": at, "on": on, "size": size, "height": height, "az": az, "world_az": True}
    d.update(kw)
    return d


def sign(text, over=None, show=0, z=6.4, color=GOLD, size=1.0, pos=None, **kw):
    d = {"text": text, "show": show, "z": z, "color": color, "size": size}
    if over:
        d["over"] = over
    if pos:
        d["pos"] = pos
    d.update(kw)
    return d


B = []

# 0 HOOK: tests handed back, the grades slam the kids into the floor (Kai's F at frame 3)
B.append(dict(
    text="In this town, every bad grade sinks you into the floor.", set=CR,
    place={"kai": [0, 1.4, 0], "lily": [-3.4, -1.0, -25], "milo": [3.4, -1.0, 25], "grimm": [1.4, -4.4, 10]},
    do=[do("kai", "face", 0, face="terror"), do("kai", "sink", 0.1, to=HEAD, dur=0.3, slam=True),
        do("kai", "face", 0.45, face="cry"),
        do("grimm", "face", 0, face="evil"), do("grimm", "hold", 0, item="homework"),
        do("lily", "face", "w3", face="worried"), do("lily", "sink", "w4", to=KNEE, dur=0.35),
        do("milo", "face", "w5", face="cry"), do("milo", "sink", "w6", to=BELLY, dur=0.3, slam=True)],
    signs=[sign("F", over="kai", show=0, z=3.2, color=RED, size=1.2),
           sign("C", over="lily", show="w3", z=6.4, color=ORANGE, size=1.2),
           sign("D", over="milo", show="w5", z=6.4, color=ORANGE, size=1.2)],
    shots=[shot(0, "kai", "medium", "chest", 0, pose_at=0.45, punch=0.15, punch_amount=0.18),
           shot("w3", ["lily", "kai", "milo"], "close", "high", 0, kick="w6")],
    sfx=[["whoosh", 0, 0.6], ["sparkle", "w5", 0.4]],
    life=[0, 0]))

# 1 C = knees
B.append(dict(
    text="Get a C, and you're in up to your knees.", set=CR,
    place={"zoe": [0, 0.8, 0], "kai": [-5, -0.8, -20, HEAD], "milo": [5, -0.8, 20, BELLY]},
    do=[do("zoe", "hold", 0, item="homework"), do("zoe", "face", "w2", face="worried"),
        do("zoe", "sink", "w2+0.1", to=KNEE, dur=0.45), do("zoe", "face", "w6", face="sad")],
    signs=[sign("C", over="zoe", show="w2", z=6.6, color=ORANGE, size=1.4)],
    shots=[shot(0, "zoe", "medium", "chest", 10), shot("w5", "zoe", "wide", "ground", 35)],
    life=[0, 0]))

# 2 F = head only
B.append(dict(
    text="Get an F, and only your head sticks out.", set=CR,
    place={"ben": [0, 0.8, 0], "zoe": [-5, -0.8, -20, KNEE], "lily": [5, -0.8, 20, KNEE]},
    do=[do("ben", "hold", 0, item="homework"), do("ben", "face", "w2", face="terror"),
        do("ben", "sink", "w2+0.1", to=HEAD, dur=0.3, slam=True), do("ben", "face", "w4", face="cry")],
    signs=[sign("F", over="ben", show="w2", z=6.6, color=RED, size=1.4)],
    shots=[shot(0, "ben", "medium", "chest", -10), shot("w4", "ben", "close", "ground", 20)],
    life=[0, 0]))

# 3 Theo, sunk to the belly, plows down the hallway
B.append(dict(
    text="I'm Theo, and I'm already in up to my belly.", set="school_hall",
    place={"theo": [-6, 0.5, -80, BELLY]},
    do=[do("theo", "walk", 0, to=[0, 0.8], plow=True), do("theo", "face", 0, face="neutral"),
        do("theo", "wave", "w1", face="happy"), do("theo", "face", "w4", face="sad")],
    shots=[shot(0, "theo", "medium", "chest", 40, follow=True, world_az=False),
           shot("w5", "theo", "medium", "ground", -20)],
    life=[4, 2]))

# 4 Nora, straight A's
B.append(dict(
    text="My best friend Nora gets straight A's.", set="school_hall",
    place={"theo": [-1.8, 0.6, -30, BELLY], "nora": [1.8, 0.3, 30]},
    do=[do("nora", "hold", 0, item="homework"), do("nora", "face", "w3", face="smug"),
        do("theo", "face", 0, face="happy"), do("theo", "look", "w3", turn=-20)],
    signs=[sign("A", pos=[0.9, 0.3, 6.6], show="w5", color=GREEN, size=1.1),
           sign("A", pos=[1.8, 0.3, 7.0], show="w5+0.12", color=GREEN, size=1.1),
           sign("A", pos=[2.7, 0.3, 6.6], show="w5+0.24", color=GREEN, size=1.1)],
    shots=[shot(0, ["theo", "nora"], "medium", "chest", 0), shot("w4", "nora", "medium", "chest", 15)],
    life=[1, 2]))

# 5 Nora walks right over everybody (on their heads)
heads = {"kai": -3.9, "ben": -1.3, "dex": 1.3, "lily": 3.9}
B.append(dict(
    text="She walks right over everybody.", set="school_hall",
    place=dict({k: [x, 0.5, 0, 4.0] for k, x in heads.items()}, nora=[-5.2, 0.5, -90, -1.15]),
    contacts=[["kai", "ben", 0, "end"], ["ben", "dex", 0, "end"], ["dex", "lily", 0, "end"]],
    do=[do("nora", "walk", 0, to=[5.4, 0.5]), do("nora", "face", 0, face="smug")]
       + [do(k, "face", max(0.0, (x + 5.2) / 10.6 * 1.2 - 0.1), face="pain") for k, x in heads.items()],
    shots=[shot(0, "nora", "medium", "chest", 60, follow=True, world_az=False),
           shot("w3", "nora", "medium", "high", 50, follow=True, world_az=False)],
    life=[2, 2]))

# 6 a new teacher walks in
B.append(dict(
    text="But this year, we got a new teacher.", set=CR,
    place={"grimm": [12, 2.5, 90], "theo": [-2.5, 1.5, 30, BELLY], "nora": [-6.0, 0.8, 30]},
    do=[do("grimm", "walk", 0, to=[3.5, 1.0]), do("grimm", "face", 0, face="smug"),
        do("grimm", "face", "w5", face="evil"), do("grimm", "turn", "w5", yaw=0),
        do("theo", "face", "w6", face="worried"), do("nora", "face", "w6", face="worried")],
    shots=[shot(0, "grimm", "wide", "chest", 30, follow=True, world_az=False),
           shot("w6", "grimm", "close", "chest", 10, punch="w7", pose_at="w6+0.3")],
    life=[0, 0]))

# 7 Mr. Grimm, never an A
B.append(dict(
    text="Mr. Grimm. He has never given anyone an A.", set=CR,
    place={"grimm": [3.5, -9.5, 0]},
    do=[do("grimm", "face", 0, face="evil"), do("grimm", "pose", "w0", pose="arms_crossed", keep=True),
        do("grimm", "look", "w4", turn=22), do("grimm", "look", "w5", turn=-22), do("grimm", "look", "w6", turn=0),
        do("grimm", "face", "w7", face="smug")],
    signs=[sign("NO A's", over="grimm", show="w7", z=7.4, color=RED, size=1.1)],
    shots=[shot(0, "grimm", "close", "chest", 15, punch="w1"), shot("w2", "grimm", "medium", "chest", -10)],
    life=[0, 0]))

# 8 impossible tests
B.append(dict(
    text="His tests are impossible.", set=CR,
    place={"lily": [0, 1.0, 0, KNEE], "grimm": [4.0, -3.0, -20]},
    do=[do("lily", "hold", 0, item="homework"), do("lily", "face", 0, face="worried"),
        do("lily", "face", "w3", face="dizzy"), do("grimm", "face", 0, face="smug"),
        do("grimm", "pose", 0, pose="arms_crossed", keep=True)],
    signs=[sign("???", over="lily", show="w3", z=6.4, color=GOLD, size=1.1)],
    shots=[shot(0, "lily", "medium", "chest", -15)],
    life=[0, 0]))

# 9 the whole class sank
klass = {"ivy": [-4.8, 2.2, -15], "theo": [-1.6, 2.2, -5], "kai": [1.6, 2.2, 5], "zoe": [4.8, 2.2, 15],
         "lily": [-3.2, -0.6, -10], "nora": [0, -0.6, 0], "ben": [3.2, -0.6, 10]}
depth9 = {"ivy": CHEST, "theo": BELLY, "kai": HEAD, "zoe": KNEE, "lily": SHOULDER, "ben": HEAD}
B.append(dict(
    text="After the first one, the whole class sank.", set=CR,
    place=klass,
    do=[do(k, "hold", 0, item="homework", arm="down") for k in klass]
       + [do(k, "sink", "w6+%.2f" % (0.07 * j), to=d, dur=0.3, slam=(j % 2 == 0))
          for j, (k, d) in enumerate(depth9.items())]
       + [do(k, "face", "w6", face="cry") for k in depth9] + [do("nora", "face", "w6", face="smug")],
    shots=[shot(0, list(klass), "medium", "high", 0), shot("w5", list(klass), "medium", "high", 25, kick="w6")],
    sfx=[["thud", "w6+0.2", 0.6]],
    life=[0, 0]))

# 10 except Nora
B.append(dict(
    text="Except Nora.", set=CR,
    place={k: v + ([depth9[k]] if k in depth9 else []) for k, v in klass.items()},
    contacts=[["nora", "lily", 0, "end"], ["nora", "ben", 0, "end"]],
    do=[do("nora", "pose", 0, pose="hips", face="smug", keep=True)],
    signs=[sign("A+", over="nora", show="w1", z=6.6, color=GREEN, size=1.2)],
    shots=[shot(0, "nora", "medium", "ground", 0)],
    sfx=[["sparkle", "w1", 0.5]],
    life=[0, 0]))

# 11 one rule nobody remembers
B.append(dict(
    text="But there's one rule nobody remembers.", set=CR,
    place={"theo": [0, 1.0, 0, BELLY], "kai": [-4.5, -0.5, -20, HEAD], "zoe": [4.5, -0.5, 20, KNEE]},
    do=[do("theo", "face", 0, face="sus"), do("theo", "pose", "w1", pose="think", keep=True),
        do("theo", "look", "w3", turn=20, nod=-10)],
    signs=[sign("RULE #1 ?", over="theo", show="w3", z=5.0, color=GOLD, size=0.9)],
    shots=[shot(0, "theo", "close", "chest", 10), shot("w3", "theo", "medium", "chest", -20)],
    life=[0, 0]))

# 12 teach -> rise one foot (rule explainer on the baseplate)
B.append(dict(
    text="If you teach someone something, you rise one foot.", set="baseplate",
    place={"milo": [-1.9, 0.5, -30, BELLY], "lily": [1.9, 0.3, 25]},
    do=[do("milo", "face", 0, face="happy"), do("milo", "point", "w2", xy=[1.9, 0.3]),
        do("lily", "hold", 0, item="homework"), do("lily", "nod", "w4"), do("lily", "face", "w4", face="happy"),
        do("milo", "sink", "w6", to=BELLY - 1.0, dur=0.3), do("milo", "face", "w6", face="joy")],
    signs=[sign("+1 FOOT", over="milo", show="w6", z=4.8, color=GREEN, size=1.0)],
    shots=[shot(0, ["milo", "lily"], "medium", "chest", 0), shot("w5", "milo", "medium", "ground", 20)],
    sfx=[["rise", "w6", 0.6], ["sparkle", "w6", 0.4]],
    life=[2, 1]))

# 13 the final exam
B.append(dict(
    text="Then came the final exam.", set=CR,
    place={"grimm": [3.5, -9.6, 0]},
    do=[do("grimm", "face", 0, face="evil"), do("grimm", "hold", 0, item="homework"),
        do("grimm", "point", "w3", xy=[-1.0, -13.0])],
    frames=[{"name": "chalkboard", "pos": [-1.0, -12.6, 3.2], "size": [16.0, 0.5, 5.6]}],
    shots=[shot(0, "grimm", "medium", "chest", 10), shot("w3", "prop:chalkboard", "wide", "chest", 0)],
    sfx=[["thud", "w4", 0.5]],
    life=[0, 0]))

# 14 fifty questions + the ticking clock
B.append(dict(
    text="Fifty questions, and a clock ticking on the wall.", set=CR,
    place={"theo": [0, 1.0, 0, BELLY]},
    do=[do("theo", "hold", 0, item="homework"), do("theo", "face", 0, face="worried")],
    signs=[sign("50", over="theo", show=0, z=4.6, color=GOLD, size=1.2, hide="w3")],
    frames=[{"name": "clock", "pos": [10.5, -12.4, 7.0], "size": [2.8, 0.6, 2.8]}],
    shots=[shot(0, "theo", "medium", "chest", 0), shot("w3", "prop:clock", "medium", "chest", 0, world_az=True)],
    sfx=[["tick", "w4", 0.6], ["tick", "w4+0.5", 0.6], ["tick", "w4+1.0", 0.6], ["tick", "w4+1.5", 0.6]],
    not_shown={"wall": "the clock hangs on the classroom's back wall (the word list only knows maze walls)"},
    life=[0, 0]))

# 15 first one wrong -> chest
B.append(dict(
    text="I got the first one wrong. Down to my chest.", set=CR,
    place={"theo": [-1.2, 0.8, -20, BELLY], "nora": [2.6, 0.3, 30]},
    do=[do("theo", "hold", 0, item="homework", until="w6"), do("theo", "face", 0, face="worried"),
        do("theo", "face", "w5", face="terror"), do("theo", "sink", "w6", to=CHEST, dur=0.3, slam=True),
        do("theo", "face", "w7", face="cry"), do("nora", "face", "w6", face="shock")],
    signs=[sign("X", over="theo", show="w5", z=4.6, color=RED, size=1.4)],
    shots=[shot(0, "theo", "medium", "chest", 10), shot("w6-0.1", "theo", "close", "ground", 15, punch="w6")],
    life=[0, 0]))

# 16 Nora saw me sinking
B.append(dict(
    text="Nora saw me sinking.", set=CR,
    place={"theo": [-1.2, 0.8, -10, CHEST], "nora": [2.6, 0.3, 30]},
    do=[do("nora", "face", 0, face="worried"), do("nora", "turn", 0, yaw=55),
        do("theo", "sink", "w2", to=CHEST + 0.2, dur=0.5), do("theo", "face", "w2", face="sad")],
    shots=[shot(0, ["theo", "nora"], "close", "chest", 0)],
    life=[0, 0]))

# 17 wrong on purpose
B.append(dict(
    text="So she started getting answers wrong on purpose.", set=CR,
    place={"theo": [-1.2, 0.8, -20, CHEST + 0.2], "nora": [2.6, 0.3, 30]},
    do=[do("nora", "hold", 0, item="homework"), do("nora", "face", "w1", face="grin"), do("nora", "nod", "w6"),
        do("nora", "sink", "w5", to=0.8, dur=0.4), do("theo", "face", "w6", face="shock")],
    signs=[sign("X", pos=[2.0, 0.3, 6.0], show="w5", color=RED, size=1.1),
           sign("X", pos=[3.2, 0.3, 6.3], show="w5+0.2", color=RED, size=1.1)],
    shots=[shot(0, "nora", "close", "chest", -10), shot("w5", ["theo", "nora"], "close", "chest", 0)],
    life=[0, 0]))

# 18 she sank right next to me: shoulders, chin
B.append(dict(
    text="She sank right next to me. Down to her shoulders. Down to her chin.", set=CR,
    place={"theo": [-1.6, 0.8, -25, CHEST + 0.2], "nora": [2.2, 0.5, 25, 0.8]},
    do=[do("nora", "sink", "w1", to=BELLY, dur=0.3, slam=True), do("nora", "face", "w2", face="happy"),
        do("nora", "sink", "w6", to=SHOULDER, dur=0.3, slam=True),
        do("nora", "sink", "w10", to=CHIN, dur=0.3, slam=True), do("nora", "face", "w11", face="grin"),
        do("theo", "face", "w1", face="shock"), do("theo", "face", "w10", face="teary")],
    shots=[shot(0, ["theo", "nora"], "close", "high", 0), shot("w6-0.1", "nora", "close", "ground", -10),
           shot("w10-0.1", ["theo", "nora"], "close", "high", 20, punch="w10")],
    life=[0, 0]))

# 19 realized: bad at math
B.append(dict(
    text="That's when I realized. I'm bad at math.", set=CR,
    place={"theo": [-1.6, 0.8, -15, CHEST + 0.2], "nora": [2.2, 0.5, 25, CHIN]},
    do=[do("theo", "face", 0, face="sus"), do("theo", "face", "w2", face="shock"),
        do("theo", "face", "w5", face="dizzy"), do("nora", "face", 0, face="happy")],
    signs=[sign("7 x 8 = ?", over="theo", show="w5", z=4.4, color=GOLD, size=0.9)],
    shots=[shot(0, "theo", "close", "chest", 10, punch="w2"), shot("w4", "theo", "medium", "chest", -10)],
    sfx=[["ding", "w3", 0.5]],
    life=[0, 0]))

# 20 the best skateboarder in school (flash: hallway, ollie + flip)
B.append(dict(
    text="But I'm the best skateboarder in school.", set="school_hall",
    place={"theo": [-7, 0.6, -90]},
    do=[do("theo", "face", 0, face="joy")],
    skate=[{"who": "theo", "at": 0, "path": [["w6+0.2", 7, 0.6]], "ollie": ["w3"], "flip": True}],
    shots=[shot(0, "theo", "medium", "chest", 55, follow=True, world_az=False),
           shot("w3-0.1", "theo", "wide", "ground", 40, follow=True, world_az=False)],
    sfx=[["whoosh", "w3", 0.5]],
    life=[2, 1]))

# 21 grabbed my skateboard, taught the whole class to skate
B.append(dict(
    text="So I grabbed my skateboard and taught the whole class to skate.", set=CR,
    place={"theo": [0, 0.6, 0, CHEST + 0.2], "kai": [-6.0, 4.2, -90], "zoe": [-8.5, 4.2, -90],
           "ben": [6.2, -0.2, 30], "lily": [-4.6, -0.8, -20, SHOULDER], "ivy": [2.6, -1.8, 20, CHEST]},
    props=[{"prop": "skateboard", "name": "skateboard", "pos": [1.8, 1.8, 0], "yaw": 70,
            "path": [[0, 1.8, 1.8, 70, 0, 0], ["w2", 1.8, 1.8, 70, 0, 0], ["w2+0.25", 0.0, 1.9, 90, 0, 0],
                     ["w3+0.1", 0.0, 1.9, 90, 0, 0], ["w4", 0.0, 0.7, 90, 2.7, 0], ["w5+0.3", 0.0, 0.7, 90, 2.85, 0],
                     ["w6", 0.0, 0.7, 90, 2.7, 0]]}],
    do=[do("theo", "face", 0, face="sus"), do("theo", "face", "w2", face="joy"),
        do("theo", "pose", "w3+0.1", pose={"arms.swing": (178, 178), "arms.raise": (-4, -4), "head.nod": -10},
           keep=True),
        do("kai", "face", 0, face="joy"), do("zoe", "face", 0, face="joy"), do("ben", "face", 0, face="joy"),
        do("lily", "face", "w6", face="shock"), do("ivy", "face", "w6", face="happy")],
    contacts=[["ben", "ivy", 0, "end"]],
    skate=[{"who": "kai", "at": "w6", "path": [["w11+0.3", 4.0, 4.2]], "push": ["w6+0.3", "w8"]},
           {"who": "zoe", "at": "w7", "path": [["w11+0.4", 0.5, 4.2]], "push": ["w7+0.3", "w9"]},
           {"who": "ben", "at": "w8", "ollie": ["w10"], "flip": True}],
    shots=[shot(0, "theo", "medium", "chest", 0), shot("w6", "kai", "medium", "chest", 45, follow=True, world_az=False)],
    not_shown={"ride": "they ride skateboards (clip story.py 'skate'); the engine's ride verb is a bike"},
    life=[0, 0]))

# 22 Kai: push
B.append(dict(
    text="Kai learned to push.", set=CR,
    place={"kai": [-5.0, 1.6, -90], "lily": [-2.5, -2.4, -15, SHOULDER], "milo": [2.5, -2.4, 15, BELLY]},
    do=[do("kai", "face", 0, face="joy"), do("lily", "face", 0, face="happy"), do("milo", "face", 0, face="happy")],
    skate=[{"who": "kai", "at": 0, "path": [["w3+0.4", 4.5, 1.6]], "push": [0.2, "w3+0.2"]}],
    shots=[shot(0, "kai", "medium", "chest", 50, follow=True, world_az=False)],
    life=[0, 0]))

# 23 Zoe: turn
B.append(dict(
    text="Zoe learned to turn.", set=CR,
    place={"zoe": [-4.5, 3.0, -135], "ivy": [-4.5, -2.6, -15, CHEST], "dex": [5.0, -1.0, 15, KNEE]},
    do=[do("zoe", "face", 0, face="joy")],
    skate=[{"who": "zoe", "at": 0, "path": [["w1", -2.2, 0.8], ["w2", 0.8, 0.6], ["w3+0.3", 3.8, 3.0]]}],
    shots=[shot(0, "zoe", "wide", "chest", 30, follow=True, world_az=False)],
    life=[0, 0]))

# 24 Ben: stop
B.append(dict(
    text="Ben learned to stop.", set=CR,
    place={"ben": [-6.0, 1.2, -90], "kai": [4.5, -1.0, 20]},
    do=[do("ben", "face", 0, face="grin"), do("kai", "face", "w3", face="joy")],
    skate=[{"who": "ben", "at": 0, "on": True, "path": [["w3", 1.5, 1.2]], "stop": True}],
    shots=[shot(0, "ben", "medium", "chest", 60, follow=True, world_az=False)],
    life=[0, 0]))

# 25 one foot, two feet
B.append(dict(
    text="One foot. Two feet.", set=CR,
    place={"theo": [0, 1.0, 0, CHEST + 0.2], "kai": [3.8, 0.0, 30], "zoe": [-3.8, 0.0, -30]},
    do=[do("theo", "sink", "w0", to=CHEST + 0.2 - 1.0, dur=0.22), do("theo", "face", "w0", face="joy"),
        do("theo", "sink", "w2", to=CHEST + 0.2 - 2.0, dur=0.22),
        do("kai", "face", 0, face="happy"), do("zoe", "face", 0, face="happy")],
    signs=[sign("+1 FOOT", over="theo", show="w0", z=5.2, color=GREEN, size=0.9, hide="w2"),
           sign("+2 FEET", over="theo", show="w2", z=5.6, color=GREEN, size=1.0)],
    shots=[shot(0, "theo", "medium", "ground", 0)],
    sfx=[["rise", "w0", 0.6], ["rise", "w2", 0.7]],
    life=[0, 0]))

# 26 everybody popped out
pop = {"nora": ([0, 1.2, 0], CHIN, "w0+0.05"), "theo": ([-2.8, 4.0, -15], 1.2, "w1"),
       "lily": ([2.8, 4.0, 15], SHOULDER, "w1+0.15"), "dex": ([-4.6, -1.2, -5], KNEE, "w2"),
       "ben": ([4.6, -1.2, 5], HEAD, "w2+0.15")}
B.append(dict(
    text="Everybody popped out of the floor.", set=CR,
    place={k: v[0] + [v[1]] for k, v in pop.items()},
    do=[do(k, "pop", v[2]) for k, v in pop.items()] + [do(k, "face", v[2], face="joy") for k, v in pop.items()],
    contacts=[["ben", "dex", 0, "end"]],
    shots=[shot(0, list(pop), "medium", "high", 0), shot("w3", list(pop), "medium", "high", -25)],
    life=[0, 0]))

# 27 Nora first
B.append(dict(
    text="Nora popped out first.", set=CR,
    place={"nora": [0.5, 0.6, 0, CHIN], "theo": [-3.4, 0.8, -25, 1.2]},
    do=[do("nora", "face", 0, face="happy"), do("nora", "pop", "w1"), do("nora", "face", "w1", face="joy"),
        do("theo", "face", "w2", face="happy"), do("theo", "pop", "w3")],
    shots=[shot(0, "nora", "medium", "ground", 0), shot("w3-0.1", ["theo", "nora"], "medium", "chest", 10)],
    sfx=[["sparkle", "w1", 0.4]],
    life=[0, 0]))

# 28 Grimm laughed: not on the test
B.append(dict(
    text="Mr. Grimm laughed. Skateboarding isn't on the test!", set=CR,
    place={"grimm": [3.5, -9.6, 0]},
    do=[do("grimm", "face", "w1", face="joy"),
        do("grimm", "pose", "w1", pose={"torso.pitch": -14, "head.nod": -16, "arms.swing": (25, 25),
                                         "arms.raise": (18, 18)}),
        do("grimm", "hold", "w3", item="homework"), do("grimm", "face", "w3", face="smug"),
        do("grimm", "point", "w6", xy=[0.0, 4.0], face="evil")],
    shots=[shot(0, "grimm", "close", "chest", 15, punch="w2"), shot("w3", "grimm", "medium", "chest", -15)],
    life=[0, 0]))

# 29 so I taught him too (the board rolls over to him)
B.append(dict(
    text="So I taught him too.", set=CR,
    place={"theo": [-3.2, 1.2, -50], "grimm": [3.0, -0.8, 50]},
    props=[{"prop": "skateboard", "name": "board", "pos": [-1.8, 0.9, 0], "yaw": 110,
            "path": [[0, -1.8, 0.9, 110, 0, 0], ["w1", -1.8, 0.9, 110, 0, 0], ["w3+0.2", 1.4, -0.3, 110, 0, 0]]}],
    do=[do("theo", "face", 0, face="grin"), do("theo", "point", "w1", xy=[1.4, -0.3]),
        do("grimm", "face", 0, face="smug"), do("grimm", "face", "w3", face="sus")],
    shots=[shot(0, ["theo", "grimm"], "medium", "chest", 0)],
    sfx=[["whoosh", "w1", 0.3]],
    life=[0, 0]))

# 30 he stepped on the board
B.append(dict(
    text="He stepped on the board.", set=CR,
    place={"grimm": [3.0, -0.8, 50], "theo": [-3.2, 1.2, -50]},
    do=[do("grimm", "face", 0, face="smug"), do("theo", "face", 0, face="grin")],
    skate=[{"who": "grimm", "at": "w1", "board": [1.4, -0.3], "face": "smug", "name": "board"}],
    shots=[shot(0, "grimm", "wide", "ground", 10)],
    not_shown={},
    life=[0, 0]))

# 31 slammed, sank all the way down
B.append(dict(
    text="And slammed into the floor so hard, he sank all the way down.", set=CR,
    place={"grimm": [1.4, -0.3, 20, -0.42], "theo": [-3.2, 1.6, -40], "nora": [-6.8, 3.4, -40],
           "kai": [5.8, 2.6, 40]},
    props=[{"prop": "skateboard", "name": "board", "pos": [1.4, -0.3, 0], "yaw": 20,
            "path": [[0, 1.4, -0.3, 20, 0, 0], ["w1", 1.4, -0.3, 20, 0, 0], ["w1+0.3", 3.5, 1.2, 200, 2.2, 0],
                     ["w1+0.6", 5.0, -0.6, 380, 0, 0], ["w3", 6.5, -1.2, 380, 0, 0]]}],
    do=[do("grimm", "face", 0, face="smug"), do("grimm", "sink", "w1", to=CHEST, dur=0.2, slam=True),
        do("grimm", "face", "w1", face="terror"), do("grimm", "sink", "w6", to=CHIN, dur=0.3, slam=True),
        do("grimm", "sink", "w9", to=GONE, dur=0.7), do("theo", "shock", "w2"), do("nora", "shock", "w2"),
        do("kai", "shock", "w2")],
    shots=[shot(0, "grimm", "medium", "ground", 0, kick="w1"), shot("w5", "grimm", "medium", "ground", 15),
           shot("w9-0.1", ["theo", "grimm"], "close", "high", 0)],
    sfx=[["thud", "w1", 1.0], ["whoosh", "w9", 0.5]],
    life=[0, 0]))

# 32 teaches from a hole in the floor
B.append(dict(
    text="Now Mr. Grimm teaches from a hole in the floor.", set=CR,
    place={"grimm": [3.5, -9.6, 0, CHIN], "theo": [-2.5, 0.5, 160], "nora": [1.0, 0.8, 170]},
    do=[do("grimm", "face", 0, face="talk"),
        do("grimm", "pose", "w3", pose={"rarm.swing": 165, "rarm.raise": -12}, keep=True),
        do("grimm", "face", "w6", face="sad")],
    shots=[shot(0, "grimm", "medium", "ground", 0), shot("w5", "grimm", "close", "ground", -15)],
    life=[0, 0]))

# 33 everybody gets an A
kids = {"theo": [-4.5, 1.6, -20], "nora": [-1.5, -0.6, -5], "kai": [1.5, 1.6, 5], "zoe": [4.5, -0.6, 20]}
B.append(dict(
    text="And everybody gets an A.", set=CR,
    place=kids,
    do=[do(k, "hold", 0, item="homework") for k in kids] + [do(k, "face", 0, face="joy") for k in kids]
       + [do(k, "hop", "w2+%.2f" % (0.08 * j)) for j, k in enumerate(kids)],
    signs=[sign("A", over=k, show="w3+%.2f" % (0.08 * j), z=6.6, color=GREEN, size=1.1) for j, k in enumerate(kids)],
    shots=[shot(0, list(kids), "medium", "chest", 0)],
    sfx=[["ding", "w3", 0.5], ["sparkle", "w3", 0.4]],
    life=[0, 0]))

for b in B:
    if not b.get("not_shown"):
        b.pop("not_shown", None)

plan = {"cast": {"theo": "theo", "nora": "nora", "grimm": "teacher", "kai": "kai", "zoe": "zoe", "ben": "ben",
                 "lily": "lily", "milo": "milo", "ivy": "ivy", "dex": "dex"},
        "belly": False, "beats": B}

# the words must stay exactly the script, in order
script = open(os.path.join(CLIP, "script.txt"), encoding="utf8").read().split()
words = [w for b in B for w in b["text"].split()]
assert words == script, [(i, a, b) for i, (a, b) in enumerate(zip(words, script)) if a != b][:3] or (len(words), len(script))
json.dump(plan, open(os.path.join(CLIP, "plan.json"), "w", encoding="utf8"), indent=1)
print("beats", len(B))
