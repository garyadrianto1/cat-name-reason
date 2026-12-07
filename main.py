import os

ENTRY = """Knalpot, because he runs to the gate only for Pak Dedi's motorcycle and ignores every other engine on the street; he still beats the rider to the gate."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
try:
    os.makedirs(out_dir, exist_ok=True)
    probe_path = os.path.join(out_dir, ".write-probe")
    probe_file = open(probe_path, "w")
    probe_file.write("ok")
    probe_file.close()
    os.remove(probe_path)
except OSError:
    out_dir = os.getcwd()
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
