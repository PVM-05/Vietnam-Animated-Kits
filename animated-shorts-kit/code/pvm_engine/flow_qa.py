"""Frame-based QA and edit graph for data-driven PVM episodes (no Blender imports)."""
import math

GATES = (
    "G1_GROUND", "G2_ANATOMY", "G3_CLIP", "G4_DENSITY", "G5_CAMERA_CLEAR",
    "G6_ANIM_IK", "G7_CRISP_SHADOW", "G8_FACE_TRANSITION", "G9_RICKS_PROFILE",
)


def gate_result(label, checks):
    """None means not run, an empty list means executed and passed."""
    details = {}
    states = {}
    for name in GATES:
        value = checks.get(name)
        states[name] = ("NOT_APPLICABLE" if value == "NOT_APPLICABLE" else
                        "NOT_RUN" if value is None else "FAIL" if value else "PASS")
        details[name] = [] if isinstance(value, str) or value is None else list(value)
    return dict(label=label, gates=details, status=states, total=len(GATES),
                passed=sum(s == "PASS" for s in states.values()),
                ok=all(s in ("PASS", "NOT_APPLICABLE") for s in states.values()))


def verify_timeline(plan):
    """Enforce one shared frame clock for edit, captions and voice."""
    fps = plan["fps"]
    scenes = plan["scenes"]
    cursor = 0
    issues = []
    for i, scene in enumerate(scenes):
        name = scene["id"]
        if scene["start"] != cursor:
            issues.append(f"{name}: non-contiguous scene start")
        cursor += scene["frames"]
        transition = scene["transition"]
        if i == len(scenes) - 1 and transition != "end":
            issues.append(f"{name}: final scene must end")
        if transition == "dissolve":
            if not round(6 * fps / 30) <= scene["pad"] <= round(8 * fps / 30):
                issues.append(f"{name}: dissolve outside 6–8 frames at 30 fps")
        elif transition not in ("cut", "end") or scene["pad"]:
            issues.append(f"{name}: invalid cut/end padding")
    if cursor != plan["frames"]:
        issues.append("Scene lengths disagree with episode clock")
    joins = scenes[:-1]
    if 5<=len(joins)<=10*plan.get("max_cuts",2):
        dissolved = sum(s["transition"] == "dissolve" for s in joins)
        lo, hi = math.ceil(.78 * len(joins)), math.floor(.90 * len(joins))
        if lo > hi:
            lo = hi = round(.84 * len(joins))
        if not lo <= dissolved <= hi:
            issues.append(f"Dissolves: {dissolved}/{len(joins)}; expected {lo}–{hi} joins (78–90%, rounded for short recipes)")
    previous = 0
    for c in plan["caps"]:
        first, last = round(c["start"] * fps), round(c["end"] * fps)
        if not c["text"].strip() or not previous <= first < last <= cursor:
            issues.append(f"Invalid caption range: {first}..{last}")
        if not (math.isclose(c["start"] * fps, first) and math.isclose(c["end"] * fps, last)):
            issues.append("Caption is off the frame clock")
        previous = last
    return issues


def edit_graph(scenes, fps):
    """Only a dissolve overlaps shots. Cuts use concat, not a fractional xfade."""
    graph = [
        f"[{i}:v]fps={fps},trim=end_frame={s['frames'] + s['pad']},"
        f"setsar=1,format=yuv420p,settb=1/{fps},setpts=N[s{i}]"
        for i, s in enumerate(scenes)
    ]
    previous = "[s0]"
    for i in range(1, len(scenes)):
        outgoing, incoming = scenes[i - 1:i + 1]
        out = f"[join{i}]"
        if outgoing["transition"] == "dissolve":
            offset = incoming["start"] / fps
            duration = outgoing["pad"] / fps
            op = f"xfade=transition=fade:offset={offset:.9f}:duration={duration:.9f}"
        else:
            op = "concat=n=2:v=1:a=0"
        length = incoming["start"] + incoming["frames"] + incoming["pad"]
        graph.append(f"{previous}[s{i}]{op},fps={fps},trim=end_frame={length},settb=1/{fps},setpts=N{out}")
        previous = out
    return ";".join(graph), previous
