"""Original deterministic timeline helpers, usable outside Blender."""
import json, math
from pathlib import Path

def clamp(v, low=0.0, high=1.0):
    return max(low, min(high, v))

def ease(v):
    t = clamp(v)
    return t*t*t*(10+t*(-15+6*t))

def mix(a,b,t):
    return a+(b-a)*t

def load_plan(path):
    p = json.loads(Path(path).read_text())
    if p.get("fps") != 30 or not 0 < p.get("duration", 0) <= 180:
        raise ValueError("plan must use 30 fps and 0–180 seconds")
    count=round(p["fps"]*p["duration"])
    if abs(count-p["fps"]*p["duration"])>1e-6: raise ValueError("duration must be whole frames")
    prev=0
    for b in p["beats"]:
        if b["start"]!=prev or b["end"]<=b["start"] or not b["action"].strip(): raise ValueError("beats must cover timeline without gaps")
        prev=b["end"]
    if prev!=count: raise ValueError("beats do not cover all frames")
    keys=p["camera"]
    if len(keys)<2 or keys[0]["frame"]!=0 or keys[-1]["frame"]!=count-1 or any(a["frame"]>=b["frame"] for a,b in zip(keys,keys[1:])):
        raise ValueError("camera keys must span ordered frame range")
    for k in keys:
        if len(k["position"])!=3 or len(k["target"])!=3 or not 12<=k["lens"]<=120: raise ValueError("invalid camera key")
        if not all(math.isfinite(n) for n in k["position"]+k["target"]+[k["lens"]]): raise ValueError("non-finite camera")
    return p

def sample_camera(keys, f):
    """Time-aware Hermite tangents for continuous camera velocity; endpoints stop.
    For tight geometry, insert deliberate clearance keys and inspect rendered motion."""
    f=clamp(f,keys[0]["frame"],keys[-1]["frame"])
    i=next((i for i in range(len(keys)-1) if f<=keys[i+1]["frame"]),len(keys)-2)
    a,b=keys[i],keys[i+1]; d=b["frame"]-a["frame"]; u=(f-a["frame"])/d
    def tang(j,key,k):
        if j==0 or j==len(keys)-1 or keys[j].get("hold"): return 0
        x,y=keys[j-1],keys[j+1]
        return (y[key][k]-x[key][k])/(y["frame"]-x["frame"])
    def vec(key):
        return [(2*u**3-3*u*u+1)*a[key][k]+(u**3-2*u*u+u)*d*tang(i,key,k)+(-2*u**3+3*u*u)*b[key][k]+(u**3-u*u)*d*tang(i+1,key,k) for k in range(3)]
    return vec("position"),vec("target"),mix(a["lens"],b["lens"],ease(u))

def two_link(root, target, l1, l2, bend=1):
    """Planar elbow at fixed segment length; return endpoint error if unreachable."""
    dx,dy=target[0]-root[0],target[1]-root[1]; d=max(1e-9,math.hypot(dx,dy))
    reach=clamp(d,abs(l1-l2)+1e-6,l1+l2-1e-6)
    a=math.atan2(dy,dx); q=math.acos(clamp((l1*l1+reach*reach-l2*l2)/(2*l1*reach),-1,1))
    elbow=(root[0]+l1*math.cos(a+bend*q),root[1]+l1*math.sin(a+bend*q))
    end=(root[0]+reach*math.cos(a),root[1]+reach*math.sin(a))
    return elbow,end,abs(d-reach)

def action_time(keys, screen_frame, action_end):
    """Map screen time to independently evaluated action time.

    Each key is (screen_frame, action_frame). Increasing screen keys span
    the desired playback range. Equal action keys hold; decreasing keys
    reverse. Keep camera and narration on screen time. Linear segments are
    continuous, but rate changes may be abrupt; use appropriate intermediate
    keys for a deliberate ramp. Never silently clamp an invalid request.
    """
    if not math.isfinite(action_end) or action_end < 0 or len(keys)<2:
        raise ValueError("invalid action bounds or key count")
    if not math.isfinite(screen_frame):
        raise ValueError("non-finite screen frame")
    if any(not math.isfinite(s) or not math.isfinite(a) or s<0 or not 0<=a<=action_end for s,a in keys):
        raise ValueError("action or screen key out of range")
    if keys[0][0]!=0 or any(a[0]>=b[0] for a,b in zip(keys,keys[1:])):
        raise ValueError("screen keys must be strictly ordered from zero")
    if not 0<=screen_frame<=keys[-1][0]:
        raise ValueError("screen frame out of range")
    for (s0,a0),(s1,a1) in zip(keys,keys[1:]):
        if screen_frame<=s1:
            return mix(a0,a1,(screen_frame-s0)/(s1-s0))
    return keys[-1][1]
