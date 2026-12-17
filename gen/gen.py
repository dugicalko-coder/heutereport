import os, sys, json, base64, urllib.request, concurrent.futures as cf
KEY = os.environ["OPENAI_API_KEY"]
MODEL = os.environ.get("MODEL", "gpt-image-1")
OUT = sys.argv[1]
jobs = json.load(open(sys.argv[2]))
only = sys.argv[3:]
STYLE = (" Photorealistic editorial news photograph for a Vienna local news website, natural light, "
         "shot on a full-frame camera, 35mm, realistic colours, no text, no logos, no watermarks, "
         "no recognisable faces (people only from behind or far away).")
def run(j):
    name, prompt = j
    path = os.path.join(OUT, name + ".jpg")
    if os.path.exists(path): return name, "skip"
    body = json.dumps({"model": MODEL, "prompt": prompt + STYLE, "size": "1536x1024",
                       "quality": "medium", "output_format": "jpeg", "output_compression": 78, "n": 1}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=body,
          headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=300))
        open(path, "wb").write(base64.b64decode(r["data"][0]["b64_json"]))
        return name, "ok"
    except urllib.error.HTTPError as e:
        return name, "ERR %s %s" % (e.code, e.read()[:300])
    except Exception as e:
        return name, "ERR %r" % e
sel = [j for j in jobs if not only or j[0] in only]
with cf.ThreadPoolExecutor(5) as ex:
    for n, s in ex.map(run, sel): print(n, s, flush=True)
