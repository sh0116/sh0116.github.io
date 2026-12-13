#!/usr/bin/env python3
"""Copy publishable notes from the private Obsidian vault into ./content.

Rules (fail closed):
  * only files under <vault>/wiki/ are considered
  * frontmatter must contain `public: true`
  * `draft: true` or `status: draft` is skipped
  * internal files (log.md, hot.md, meta/) are never published
  * a note containing a BLOCK pattern (secrets, server paths, private hosts)
    is NOT copied; it is listed in the report so a human can fix it
  * referenced attachments are copied from <vault>/_attachments
  * files previously published but no longer eligible are removed

Publishing needs a human's approval of the exact preview (vault AGENTS.md §6.7):
  python3 scripts/publish.py                         # preview: new / changed / removed / blocked + approval code
  python3 scripts/publish.py --diff                  # same, with a diff of each changed note
  python3 scripts/publish.py --apply --approve CODE  # write into ./content; refused if the plan changed
The approval code is a hash of everything the apply would write and remove, so an apply can
only ever do what was previewed. Committing and pushing content/ is a separate, manual step.
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
MANIFEST = ROOT / "scripts" / ".published.json"
ALLOW = ROOT / "scripts" / "publish-allow.txt"  # reviewed false positives: "<rel path>  <pattern name>"

EXCLUDE_NAMES = {"log.md", "hot.md"}
EXCLUDE_DIRS = {"meta"}

BLOCK = {
    "openai-key": r"sk-[A-Za-z0-9_-]{20,}",
    "github-token": r"gh[pousr]_[A-Za-z0-9]{20,}",
    "aws-key-id": r"AKIA[0-9A-Z]{16}",
    "slack-token": r"xox[abprs]-[A-Za-z0-9-]{10,}",
    "private-key": r"BEGIN (RSA |EC |OPENSSH |)PRIVATE KEY",
    "server-path": r"/home/pi\b",
    "tailscale-host": r"\.ts\.net\b",
    "tailscale-ip": r"\b100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b",
    "private-email": r"[\w.+-]+@(naver|gmail|daum|kakao)\.com",
    "data-path": r"(?<![\w.])/datasets?/",
    "phone-kr": r"(?<!\d)(01[016789]|02|0[3-6][1-5]|070)[- .]\d{3,4}[- .]\d{4}(?!\d)",
    "private-ip": r"\b(10\.\d{1,3}|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
}
# Patterns that would themselves reveal something (company or internal system names) stay
# outside this public repo: one "<name> <regex>" per line, '#' starts a comment.
PRIVATE_BLOCK = Path(os.environ.get("PUBLISH_BLOCK_PRIVATE",
                                    Path.home() / ".config" / "morning-report" / "block-private.txt"))
if PRIVATE_BLOCK.exists():
    for _line in PRIVATE_BLOCK.read_text().splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#"):
            _name, _, _rx = _line.partition(" ")
            BLOCK[f"private:{_name}"] = _rx.strip()
BLOCK_RE = {k: re.compile(v) for k, v in BLOCK.items()}

FM_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)
IMG_RE = re.compile(r"!\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]|!\[[^\]]*\]\(([^)\s]+)")


EMBED_RE = re.compile(r"!\[\[([^\]|#]+)((?:[|#][^\]]*)?)\]\]")


def rewrite_embeds(text, names):
    """Point vault attachment embeds at content/attachments/, where they are copied flat."""
    def sub(m):
        name = Path(m.group(1)).name
        return f"![[attachments/{name}{m.group(2)}]]" if name in names else m.group(0)
    return EMBED_RE.sub(sub, text)


def frontmatter(text):
    m = FM_RE.match(text)
    return m.group(1) if m else ""


def fm_value(fm, key):
    m = re.search(rf"^{key}:\s*(.*?)\s*$", fm, re.M)
    return m.group(1).strip("\"'") if m else None


def load_allow():
    allowed = set()
    if ALLOW.exists():
        for line in ALLOW.read_text().splitlines():
            line = line.split("#")[0].strip()
            if line:
                parts = line.split()
                allowed.add((parts[0], parts[1] if len(parts) > 1 else "*"))
    return allowed


def note_hits(rel, text, allowed):
    hits = []
    for name, rx in BLOCK_RE.items():
        if (str(rel), name) in allowed or (str(rel), "*") in allowed:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if rx.search(line):
                hits.append((name, i))
                break
    return hits


def build_plan(vault, content=None, manifest=None):
    """Everything an apply would do, computed without writing anything."""
    content = Path(content or CONTENT)
    manifest = Path(manifest or MANIFEST)
    vault = Path(vault)
    wiki, att_dir = vault / "wiki", vault / "_attachments"
    allowed = load_allow()

    selected, blocked, skipped = [], [], 0
    for p in sorted(wiki.rglob("*.md")):
        rel = p.relative_to(wiki)
        if p.name in EXCLUDE_NAMES or rel.parts[0] in EXCLUDE_DIRS:
            continue
        text = p.read_text(errors="ignore")
        fm = frontmatter(text)
        if fm_value(fm, "public") != "true" or fm_value(fm, "draft") == "true" or fm_value(fm, "status") == "draft":
            skipped += 1
            continue
        hits = note_hits(rel, text, allowed)
        if hits:
            blocked.append((f"wiki/{rel}", hits))
        else:
            selected.append((rel, text))

    attachments = {}
    for rel, text in selected:
        for m in IMG_RE.finditer(text):
            ref = m.group(1) or m.group(2)
            if ref.startswith(("http://", "https://", "data:")):
                continue
            name = Path(ref).name
            hit = next(iter(att_dir.rglob(name)), None) if att_dir.exists() else None
            if hit:
                attachments[name] = hit

    # outputs: content-relative path -> bytes
    outputs = {f"wiki/{rel}": rewrite_embeds(text, attachments).encode() for rel, text in selected}
    outputs |= {f"attachments/{name}": src.read_bytes() for name, src in attachments.items()}
    old = set(json.loads(manifest.read_text())) if manifest.exists() else set()
    new, changed = [], []
    for key, data in sorted(outputs.items()):
        dest = content / key
        if key not in old or not dest.exists():
            new.append(key)
        elif dest.read_bytes() != data:
            changed.append(key)
    removed = sorted(old - set(outputs))
    digest = hashlib.sha256()
    for key in new + changed:
        digest.update(b"W " + key.encode() + b"\0" + hashlib.sha256(outputs[key]).digest())
    for key in removed:
        digest.update(b"R " + key.encode() + b"\0")
    return {"vault": vault, "content": content, "manifest": manifest, "outputs": outputs,
            "new": new, "changed": changed, "removed": removed, "blocked": blocked, "skipped": skipped,
            "code": digest.hexdigest()[:10] if new or changed or removed else None}


def print_preview(plan, show_diff=False, out=None):
    out = out or sys.stdout
    notes = [k for k in plan["outputs"] if k.endswith(".md")]
    print(f"vault: {plan['vault']}", file=out)
    print(f"published after apply: {len(notes)} notes, {len(plan['outputs']) - len(notes)} attachments"
          f" | not public/draft: {plan['skipped']}", file=out)
    groups = [("NEW", "새로 나갈 것", plan["new"]), ("CHANGED", "바뀔 것", plan["changed"]),
              ("REMOVED", "내려갈 것", plan["removed"])]
    for tag, label, keys in groups:
        print(f"\n{tag} {label}: {len(keys)}", file=out)
        for key in keys:
            line = f"  {key}"
            if tag == "CHANGED" and key.endswith(".md"):
                a = (plan["content"] / key).read_text(errors="ignore").splitlines()
                b = plan["outputs"][key].decode(errors="ignore").splitlines()
                diff = list(difflib.unified_diff(a, b, f"live/{key}", f"next/{key}", lineterm="", n=1))
                plus = sum(1 for d in diff if d.startswith("+") and not d.startswith("+++"))
                minus = sum(1 for d in diff if d.startswith("-") and not d.startswith("---"))
                line += f"  (+{plus} -{minus})"
                if show_diff:
                    line += "\n" + "\n".join("    " + d for d in diff)
            print(line, file=out)
    print(f"\nBLOCKED 차단 (발행 안 됨): {len(plan['blocked'])}", file=out)
    for key, hits in plan["blocked"]:
        print(f"  {key}: " + ", ".join(f"{n}@L{ln}" for n, ln in hits), file=out)
    if plan["code"]:
        print(f"\n승인 코드: {plan['code']}", file=out)
        print(f"적용(승인받은 뒤에만): python3 scripts/publish.py --apply --approve {plan['code']}", file=out)
    else:
        print("\n바뀔 것 없음", file=out)


def apply(plan):
    content = plan["content"]
    for key in plan["new"] + plan["changed"]:
        dest = content / key
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(plan["outputs"][key])
    for key in plan["removed"]:
        f = content / key
        if f.exists():
            f.unlink()
    for d in sorted((content / "wiki").rglob("*"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    plan["manifest"].write_text(json.dumps(sorted(plan["outputs"]), ensure_ascii=False, indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", default=os.environ.get("VAULT", str(Path.home() / "vault")))
    ap.add_argument("--diff", action="store_true", help="show a diff of each changed note")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--approve", metavar="CODE", help="approval code printed by the preview")
    args = ap.parse_args(argv)

    plan = build_plan(args.vault)
    if not args.apply:
        print_preview(plan, args.diff)
        return 0
    if plan["code"] is None:
        print("바뀔 것 없음; 적용하지 않는다")
        return 0
    if args.approve != plan["code"]:
        print_preview(plan)
        why = "승인 코드가 필요하다" if not args.approve else "미리보기 뒤에 내용이 바뀌었다"
        print(f"\n적용 거부: {why}. 위 미리보기를 다시 승인받고 새 코드로 실행한다.", file=sys.stderr)
        return 2
    apply(plan)
    print(f"written to {plan['content']}: new {len(plan['new'])}, changed {len(plan['changed'])},"
          f" removed {len(plan['removed'])}. 다음: git diff 확인 → commit → push")
    return 0


if __name__ == "__main__":
    sys.exit(main())
