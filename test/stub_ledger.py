#!/usr/bin/env python3
"""stub_ledger.py SAVED_LEDGER_JSON PORT MODE [SEQ]: a local stand-in for the public ledger route, for testing the page's
"check a file" box against a ledger that is NOT as it must be. Serves /api/ledger?limit=&offset= from a saved copy.

  MODE honest   the saved copy as it is (the control: the page must say the chain holds)
  MODE body     entry SEQ's body has one character changed (its hash no longer fits)
  MODE drop     entry SEQ is left out (the next entry names a hash that is not the one before it)
  MODE relink   entry SEQ's body is changed AND its hash recomputed, so only the NEXT entry's prev_hash betrays it

Listens on 127.0.0.1 only. Every other path answers 404, so the page's other figures fall back to the kept ones."""
import hashlib, json, sys, urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
items = json.load(open(sys.argv[1], encoding="utf-8"))["items"]; port, mode = int(sys.argv[2]), sys.argv[3]
seq = int(sys.argv[4]) if len(sys.argv) > 4 else None
items = [dict(e) for e in items]
if mode != "honest":
    i = next(k for k, e in enumerate(items) if e["seq"] == seq)
    if mode == "drop": del items[i]
    else:
        b = json.loads(items[i]["body"]); b["outcome"] = "accepted" if b["outcome"] != "accepted" else "rejected"
        items[i]["body"] = json.dumps(b, separators=(",", ":"), ensure_ascii=False)
        if mode == "relink": items[i]["hash"] = hashlib.sha256(((items[i]["prev_hash"] or "") + items[i]["body"]).encode("utf-8")).hexdigest()
        else: assert mode == "body", mode


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path != "/api/ledger": self.send_response(404); self.send_header("Access-Control-Allow-Origin", "*"); self.end_headers(); return
        lim, off = int(q.get("limit", ["50"])[0]), int(q.get("offset", ["0"])[0]); page = items[off: off + lim]
        body = json.dumps({"items": page, "total": len(items), "has_more": off + lim < len(items)}).encode("utf-8")
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)


HTTPServer(("127.0.0.1", port), H).serve_forever()
