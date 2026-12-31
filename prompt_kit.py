#!/usr/bin/env python3
"""Build a reusable character-lock block and inject it into scene prompts."""
import argparse, json, sys
NEGATIVE="no face change, no outfit change, no extra limbs, no distorted hands, no text, no watermark, no realistic photo look unless specified"
REQUIRED=("name","appearance","outfit")
def validate_sheet(c):
    """Return a list of problems with a character sheet (empty = usable)."""
    if not isinstance(c,dict): return ["character sheet must be a JSON object"]
    problems=[]
    for key in REQUIRED:
        if not isinstance(c.get(key),str) or not c[key].strip(): problems.append(f"missing or empty: {key}")
    for key in ("style","aspect_ratio"):
        if key in c and (not isinstance(c[key],str) or not c[key].strip()): problems.append(f"{key} must be a non-empty string")
    for key in ("signature_items","colours","never_change"):
        if key not in c: continue
        if not isinstance(c[key],list): problems.append(f"{key} must be a list")
        elif any(not isinstance(item,str) or not item.strip() for item in c[key]): problems.append(f"{key} items must be non-empty strings")
    return problems
def lock_block(c):
    parts=[f"Character lock: {c['name']}",c["appearance"],c["outfit"]]
    if c.get("signature_items"): parts.append("always carries: "+", ".join(c["signature_items"]))
    if c.get("colours"): parts.append("colour palette: "+", ".join(c["colours"]))
    if c.get("never_change"): parts.append("never change: "+", ".join(c["never_change"]))
    parts.append("style: "+c.get("style","consistent character design"))
    parts.append("aspect ratio "+c.get("aspect_ratio","9:16 vertical"))
    return ". ".join(parts)+"."
def build_prompt(c,scene,tool="generic",camera="medium shot, slow push-in"):
    tool_note={"veo":"8-10 second video, smooth motion, consistent character every frame","gemini":"generate one clean still first, then animate it","generic":"single scene, clear action"}.get(tool,"single scene")
    return f"{lock_block(c)} Scene: {scene}. Camera: {camera}. {tool_note}. Negative: {NEGATIVE}."
def check_prompt(c,prompt):
    low=prompt.lower(); missing=[]
    for key in ("appearance","outfit","style"):
        words=[w.strip(".,").lower() for w in c.get(key,"").split() if len(w)>4]
        if words and not any(w in low for w in words): missing.append(key)
    for item in c.get("signature_items",[]):
        if item.lower().split()[0] not in low: missing.append("signature item: "+item)
    return missing
def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("sheet"); p.add_argument("--scene"); p.add_argument("--tool",default="generic",choices=["veo","gemini","generic"]); p.add_argument("--camera",default="medium shot, slow push-in",help="camera direction, e.g. 'close-up, static'"); p.add_argument("--check"); p.add_argument("--json",action="store_true",help="emit JSON for pipelines")
    a=p.parse_args(argv)
    try:
        with open(a.sheet) as fh: c=json.load(fh)
    except (OSError,json.JSONDecodeError) as e:
        print(f"error: cannot read character sheet: {e}",file=sys.stderr); return 2
    problems=validate_sheet(c)
    if problems:
        print("error: invalid character sheet:\n- "+"\n- ".join(problems),file=sys.stderr); return 2
    if a.check is not None:
        if not a.check.strip(): p.error("--check needs a non-empty prompt")
        m=check_prompt(c,a.check)
        if a.json: print(json.dumps({"ok":not m,"missing":m},indent=2))
        else: print("OK: lock traits present" if not m else "Missing lock traits:\n- "+"\n- ".join(m))
        return 0 if not m else 1
    if not a.scene or not a.scene.strip(): p.error("give --scene or --check")
    prompt=build_prompt(c,a.scene,a.tool,a.camera)
    if a.json: print(json.dumps({"character":c["name"],"tool":a.tool,"camera":a.camera,"lock_block":lock_block(c),"prompt":prompt,"negative":NEGATIVE},indent=2))
    else: print(prompt)
    return 0
if __name__=="__main__": sys.exit(main())
