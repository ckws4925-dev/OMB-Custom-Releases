#!/usr/bin/env python3
"""Maintenance tool for this repo's skills.

  tools/skill_registry.py check      # validate frontmatter, duplicates vs installed skills, secrets scan
  tools/skill_registry.py package    # build dist/<skill>.zip for claude.ai upload + SHA256SUMS
  tools/skill_registry.py tokens     # approx size of each SKILL.md (chars/4)
"""
import glob, hashlib, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, "skills")
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|secret_[A-Za-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY)")


def frontmatter(path):
    t = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m:
        return None, t
    fm = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
    return fm, t


def installed_names():
    """name -> list of SKILL.md texts installed elsewhere (claude.ai sync, other plugins)."""
    names = {}
    for p in glob.glob(os.path.expanduser("~/.claude/**/SKILL.md"), recursive=True):
        if "jp-marketplace" in p or "jp-engineering-skills" in p:
            continue  # our own installed plugin copy
        fm, text = frontmatter(p)
        if fm and "name" in fm:
            names.setdefault(fm["name"].strip(), []).append(text)
    return names


def check():
    errs, inst = 0, installed_names()
    for d in sorted(os.listdir(SK)):
        p = os.path.join(SK, d, "SKILL.md")
        fm, text = frontmatter(p)
        prob, note = [], []
        if not fm:
            prob.append("missing frontmatter")
        else:
            if fm.get("name") != d: prob.append(f"name '{fm.get('name')}' != dir '{d}'")
            if not re.fullmatch(r"[a-z0-9-]{1,64}", fm.get("name", "")): prob.append("bad name")
            if len(fm.get("description", "")) > 1024: prob.append("description > 1024 chars")
            if d in inst:
                if text in inst[d]:
                    note.append("synced copy up to date")
                else:
                    note.append("installed copy differs -> re-upload dist/%s.zip" % d)
        for f in glob.glob(os.path.join(SK, d, "**", "*"), recursive=True):
            if os.path.isfile(f) and SECRET.search(open(f, errors="ignore").read()):
                prob.append(f"possible secret in {os.path.relpath(f, ROOT)}")
        print(f"{'FAIL' if prob else 'OK  '} {d}" + ("" if not prob else ": " + "; ".join(prob)) + ("" if not note else "  (" + "; ".join(note) + ")"))
        errs += bool(prob)
    return 1 if errs else 0


def package():
    dist = os.path.join(ROOT, "dist"); os.makedirs(dist, exist_ok=True)
    sums = []
    for d in sorted(os.listdir(SK)):
        out = os.path.join(dist, f"{d}.zip")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(glob.glob(os.path.join(SK, d, "**", "*"), recursive=True)):
                if os.path.isfile(f) and "__pycache__" not in f:
                    z.write(f, os.path.relpath(f, SK))
        h = hashlib.sha256(open(out, "rb").read()).hexdigest()
        sums.append(f"{h}  {d}.zip"); print(out, h[:12])
    open(os.path.join(dist, "SHA256SUMS"), "w").write("\n".join(sums) + "\n")
    return 0


def tokens():
    for d in sorted(os.listdir(SK)):
        fm, t = frontmatter(os.path.join(SK, d, "SKILL.md"))
        print(f"{d:<24} desc≈{len(fm.get('description',''))//4:>4} tok  body≈{len(t)//4:>5} tok")
    return 0


if __name__ == "__main__":
    sys.exit({"check": check, "package": package, "tokens": tokens}[sys.argv[1] if len(sys.argv) > 1 else "check"]())
