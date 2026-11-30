import os, json, urllib.request, datetime
key = os.environ["GEMINI_API_KEY"]
prompt = os.environ.get("JOB_PROMPT", "Write a short useful idea for today.")
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=" + key
req = urllib.request.Request(url, json.dumps({"contents":[{"role":"user","parts":[{"text":prompt}]}]}).encode(), {"Content-Type":"application/json"})
r = json.load(urllib.request.urlopen(req))
text = r["candidates"][0]["content"]["parts"][0]["text"]
os.makedirs("output", exist_ok=True)
open("output/" + datetime.date.today().isoformat() + ".md", "w", encoding="utf-8").write(text)
