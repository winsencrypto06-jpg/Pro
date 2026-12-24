"""run_bake.py: run ONE Blender bake (bake_materials.py or bake_hero.py) with a time limit and a safe fallback (CB 2026-11-23).

Why: on "Pesawat Kain" a hero bake on a 3,400-mesh set hung for 3 hours on this CPU-only PC (and a material bake stalled 1.5 h),
with no output in the log because Blender's Python output was buffered. The film waited all night for a bake it did not need.

What it does:
  - refuses to start while another blender.exe runs (one Blender job at a time: two bakes ran out of memory);
  - runs Blender in the background with unbuffered output, all of it written to <film>/_bake_logs/<name>_<time>.log;
  - prints a heartbeat every minute (elapsed time, last log line) so a stall is visible;
  - stops Blender after --limit-min minutes (default 20) or when it exits;
  - success = the expected output file exists and is newer than the start (baked/baked.json or baked_hero/<root>.glb);
  - on timeout or failure it removes the half-written output file, writes <film>/bake_status.json and exits 0 with "FALLBACK":
    the A+ set templates then keep the kit's procedural materials (baked_set_template.js: no baked.json -> no swap;
    baked_hero_template.js: no GLB -> the kit hero model stays visible), so the three.js render goes on. Exit 1 only on bad usage.

Usage (same arguments as the bake script, after --):
  python tools/run_bake.py hero  --limit-min 20 -- --ep <film> --place <place> --root <group> [--keep-radius 14] [--px 4096]
  python tools/run_bake.py materials --limit-min 20 -- --ep <film> --place <place>
"""
import argparse, json, os, subprocess, sys, time

BLENDER = os.environ.get("BLENDER_EXE", r"C:/Program Files/Blender Foundation/Blender 5.2/blender.exe")
TOOLS = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = {"hero": "bake_hero.py", "materials": "bake_materials.py"}


def blender_running():
    try:
        out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq blender.exe", "/NH"], capture_output=True, text=True).stdout
        return "blender.exe" in out.lower()
    except Exception:
        return False


def kill_tree(p):
    try:
        subprocess.run(["taskkill", "/PID", str(p.pid), "/T", "/F"], capture_output=True)
    except Exception:
        p.kill()


def arg_of(rest, name, default=None):
    return rest[rest.index(name) + 1] if name in rest and rest.index(name) + 1 < len(rest) else default


def main():
    if "--" not in sys.argv:
        sys.exit(__doc__)
    i = sys.argv.index("--"); rest = sys.argv[i + 1:]
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=SCRIPTS); ap.add_argument("--limit-min", type=float, default=65)
    a = ap.parse_args(sys.argv[1:i])
    ep = arg_of(rest, "--ep")
    if not ep:
        sys.exit("run_bake: --ep <film> is required after --")
    ep = os.path.abspath(ep)
    if a.kind == "hero":
        root = arg_of(rest, "--root")
        if not root:
            sys.exit("run_bake: --root <group> is required for a hero bake")
        target, name = os.path.join(ep, "baked_hero", root + ".glb"), "hero_" + root
    else:
        target, name = os.path.join(arg_of(rest, "--out", os.path.join(ep, "baked")), "baked.json"), "materials_" + (arg_of(rest, "--place") or "place")
    if blender_running():
        sys.exit("run_bake: another Blender is running; one Blender job at a time (wait for it or stop it first)")

    logs = os.path.join(ep, "_bake_logs"); os.makedirs(logs, exist_ok=True)
    log_path = os.path.join(logs, "%s_%s.log" % (name, time.strftime("%Y%m%d_%H%M%S")))
    env = dict(os.environ, PYTHONUNBUFFERED="1")
    cmd = [BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", os.path.join(TOOLS, SCRIPTS[a.kind]), "--"] + rest
    t0 = time.time(); limit = a.limit_min * 60
    print("run_bake: %s, limit %g min, log %s" % (name, a.limit_min, log_path), flush=True)
    with open(log_path, "w", encoding="utf-8", errors="replace") as lf:
        p = subprocess.Popen(cmd, stdout=lf, stderr=subprocess.STDOUT, env=env)
        next_beat, reason = t0 + 60, None
        while p.poll() is None:
            time.sleep(5)
            now = time.time()
            if now - t0 > limit:
                reason = "time limit %g min reached" % a.limit_min; kill_tree(p); break
            if now >= next_beat:
                next_beat += 60
                try:
                    last = open(log_path, encoding="utf-8", errors="replace").read().strip().splitlines()[-1][:120]
                except Exception:
                    last = ""
                print("  %4.1f min  %s" % ((now - t0) / 60, last), flush=True)
        p.wait()
    mins = (time.time() - t0) / 60
    ok = reason is None and p.returncode == 0 and os.path.isfile(target) and os.path.getmtime(target) >= t0 - 1 and os.path.getsize(target) > 0
    if not ok and reason is None:
        reason = "Blender exit code %s, output %s" % (p.returncode, "missing" if not os.path.isfile(target) else "not updated")
    status = {"bake": name, "ok": ok, "minutes": round(mins, 1), "target": target, "log": log_path, "reason": reason,
              "time": time.strftime("%Y-%m-%d %H:%M:%S")}
    sp = os.path.join(ep, "bake_status.json")
    try:
        allst = json.load(open(sp, encoding="utf-8"))
    except Exception:
        allst = {}
    allst[name] = status; json.dump(allst, open(sp, "w", encoding="utf-8"), indent=1)
    if ok:
        print("run_bake: OK %s in %.1f min -> %s" % (name, mins, target), flush=True)
    else:
        if os.path.isfile(target) and os.path.getmtime(target) >= t0 - 1:
            os.remove(target)   # a half-written GLB / manifest must not reach the render
        print("run_bake: FALLBACK %s after %.1f min (%s). The A+ set keeps the kit's own materials; go on with the render. Log: %s"
              % (name, mins, reason, log_path), flush=True)


if __name__ == "__main__":
    main()
