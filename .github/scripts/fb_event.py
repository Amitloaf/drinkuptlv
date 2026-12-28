"""Read a public Facebook event and write its details as JSON for the /edit/ page.

Usage: FB_URL=... REQUEST_ID=... python fb_event.py result.json
Only looks at what Facebook shows to anyone who isn't logged in. On any problem it writes
{"error": "..."} so the edit page can tell the editor what to do.
"""
import base64
import json
import os
import re
import sys
import urllib.request
from urllib.parse import parse_qs, urlsplit

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; drinkup-event-import/1.0)",
    "Accept": "text/html,image/jpeg,image/*",  # without this Facebook sends a page with no event data
    "Accept-Language": "en-US,en;q=0.9",
}
PAGE_HOSTS = ("facebook.com", "fb.me", "fb.com")
IMAGE_HOSTS = ("fbcdn.net",)
MAX_BYTES = 10_000_000


class ImportProblem(Exception):
    """A problem whose text is shown to the editor."""


def check_host(url, allowed):
    parts = urlsplit(url)
    host = (parts.hostname or "").lower()
    if parts.scheme != "https" or not any(host == h or host.endswith("." + h) for h in allowed):
        raise ImportProblem("That isn't a Facebook event link.")


def fetch(url, allowed):
    """GET a URL, refusing to leave the allowed hosts, redirects included."""
    class SameHosts(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            check_host(newurl, allowed)
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    check_host(url, allowed)
    opener = urllib.request.build_opener(SameHosts)
    with opener.open(urllib.request.Request(url, headers=HEADERS), timeout=30) as r:
        return r.geturl(), r.read(MAX_BYTES)


def event_id(url):
    parts = urlsplit(url)
    if "/events/" in parts.path:
        ids = re.findall(r"/(\d{6,})(?=/|$)", parts.path)
        if ids:
            return ids[-1]
    # A login redirect keeps the real address in ?next=
    nxt = parse_qs(parts.query).get("next", [""])[0]
    return event_id(nxt) if nxt and nxt != url else None


def dicts(node):
    stack = [node]
    while stack:
        n = stack.pop()
        if isinstance(n, dict):
            yield n
            stack.extend(n.values())
        elif isinstance(n, list):
            stack.extend(n)


def parse(html, eid):
    """Collect the event's own fields. The page also lists other people's events, so match by id."""
    event, pages = {}, []
    for m in re.finditer(r'<script type="application/json"[^>]*>(.*?)</script>', html, re.S):
        try:
            pages.append(json.loads(m[1]))
        except ValueError:
            continue
    for page in pages:
        for d in dicts(page):
            if str(d.get("id")) == eid:
                for k, v in d.items():
                    if v not in (None, "", [], {}) and k not in event:
                        event[k] = v
    start = event.get("start_timestamp")
    if not event.get("name") or not start:
        print("no event data: page of", len(html), "characters,", len(pages), "data blocks")
        raise ImportProblem("Facebook didn't show this event. Check that the link is right and the event is public.")

    # The end time sits next to the start time in a block without an id; 0 means "not set".
    end = next((d["end_timestamp"] for page in pages for d in dicts(page)
                if d.get("start_timestamp") == start and d.get("end_timestamp")), None)

    place = event.get("event_place") or {}
    address = event.get("one_line_address")
    photo = ((event.get("cover_media_renderer") or {}).get("cover_photo") or {}).get("photo") or {}
    return {
        "id": eid,
        "url": "https://www.facebook.com/events/" + eid,
        "title": event["name"],
        "start": start,
        "end": end,
        "place": place.get("contextual_name") or place.get("name") or "",
        "address": address if isinstance(address, str) else "",
        "description": (event.get("event_description") or {}).get("text", ""),
        "canceled": bool(event.get("is_canceled")),
        "cover_url": (photo.get("full_image") or {}).get("uri", ""),
    }


def run(url):
    url = url.strip()
    check_host(url, PAGE_HOSTS)
    eid = event_id(url)
    if not eid:  # a short share link: follow it to the event
        eid = event_id(fetch(url, PAGE_HOSTS)[0])
    if not eid:
        raise ImportProblem("Couldn't find an event behind that link. Open the event on Facebook and copy its address.")
    _, body = fetch("https://www.facebook.com/events/%s/" % eid, PAGE_HOSTS)
    data = parse(body.decode("utf-8", "replace"), eid)
    cover_url = data.pop("cover_url")
    if cover_url:
        try:
            data["cover"] = base64.b64encode(fetch(cover_url, IMAGE_HOSTS)[1]).decode()
        except Exception as e:  # the rest is still useful without the cover
            print("cover failed:", type(e).__name__, e)
    return data


def main():
    try:
        result = run(os.environ.get("FB_URL", ""))
    except ImportProblem as e:
        result = {"error": str(e)}
    except Exception as e:
        print("failed:", type(e).__name__, e)
        result = {"error": "Facebook couldn't be read right now. Try again in a few minutes, or fill in the details by hand."}
    result["request_id"] = os.environ.get("REQUEST_ID", "")
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)
    print({k: (v[:80] if isinstance(v, str) else v) for k, v in result.items()})


if __name__ == "__main__":
    main()
