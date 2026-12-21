#!/usr/bin/env python3
import argparse, json
NEGATIVE="no face change, no outfit change, no extra limbs, no distorted hands, no text, no watermark, no realistic photo look unless specified"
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
def main():
    p=argparse.ArgumentParser(); p.add_argument("sheet"); p.add_argument("--scene"); p.add_argument("--tool",default="generic",choices=["veo","gemini","generic"]); p.add_argument("--check")
    a=p.parse_args(); c=json.load(open(a.sheet))
    if a.check:
        m=check_prompt(c,a.check); print("OK: lock traits present" if not m else "Missing lock traits:\n- "+"\n- ".join(m)); return
    if not a.scene: p.error("give --scene or --check")
    print(build_prompt(c,a.scene,a.tool))
if __name__=="__main__": main()
