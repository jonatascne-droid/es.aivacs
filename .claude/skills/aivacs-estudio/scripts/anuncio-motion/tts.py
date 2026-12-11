import json, sys, base64, subprocess, urllib.request, urllib.error, time
model, voice, text, out = sys.argv[1:5]
body = {"contents":[{"parts":[{"text": text}]}],
        "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent", data=json.dumps(body).encode(), headers={"Content-Type":"application/json"})
for k in range(10):
    try:
        d = json.load(urllib.request.urlopen(req, timeout=180)); break
    except urllib.error.HTTPError as e:
        if e.code in (429, 500, 503) and k < 9: time.sleep(12 * (k + 1)); continue
        raise
part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
pcm = base64.b64decode(part["data"])
rate = 24000
if "rate=" in part.get("mimeType",""): rate = int(part["mimeType"].split("rate=")[1].split(";")[0])
open(out + ".pcm","wb").write(pcm)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar",str(rate),"-ac","1","-i",out+".pcm",out],check=True)
print(out, part.get("mimeType"))
