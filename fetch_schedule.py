import json
import os
import urllib.request

SOURCE_URL = os.environ.get("DTEK_SOURCE_URL", "").strip()
GROUP = "3.2"
OUT_FILE = "schedule.json"


def main():
  if not SOURCE_URL:
    print("DTEK_SOURCE_URL not set, keeping existing schedule.json")
    return

  req = urllib.request.Request(
      SOURCE_URL,
      headers={"User-Agent": "Mozilla/5.0"},
  )
  with urllib.request.urlopen(req, timeout=20) as resp:
    raw = json.loads(resp.read().decode("utf-8"))

  if isinstance(raw, dict):
    intervals = raw.get(GROUP) or raw.get(f"GPV{GROUP}") or []
  elif isinstance(raw, list):
    intervals = raw
  else:
    intervals = []

  clean = sorted({str(x).strip() for x in intervals if "-" in str(x)})
  with open(OUT_FILE, "w", encoding="utf-8") as f:
    json.dump(clean, f, ensure_ascii=False, indent=2)
  print(f"Saved {len(clean)} intervals to {OUT_FILE}")


if __name__ == "__main__":
  main()
