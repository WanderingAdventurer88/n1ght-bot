"""HTTP cez štandardnú knižnicu. Tokeny sa nikdy nelogujú."""
from __future__ import annotations

import json
import logging
import urllib.error
import urllib.request

log = logging.getLogger("n1ght-stream-bot")


def request_json(method: str, url: str, *, token: str = "", headers: dict | None = None,
                 body: dict | None = None, form: dict | None = None, timeout: int = 20):
    data = None
    hdrs = {"User-Agent": "N1GHT-Bot/0.1", "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    if token:
        hdrs["Authorization"] = f"Bearer {token}"
    if body is not None:
        data = json.dumps(body).encode()
        hdrs["Content-Type"] = "application/json"
    elif form is not None:
        from urllib.parse import urlencode
        data = urlencode(form).encode()
        hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler(urllib.request.getproxies()))
    try:
        with opener.open(req, timeout=timeout) as resp:
            raw = resp.read()
            return resp.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read()[:2000].decode("utf-8", "replace")
        log.warning("%s %s -> HTTP %s %s", method, url.split("?")[0], exc.code, raw[:300])
        try:
            data = json.loads(raw) if raw else {}
        except ValueError:
            data = {"message": raw[:300]}
        return exc.code, data if isinstance(data, dict) else {"data": data}
    except OSError as exc:
        log.warning("%s %s zlyhalo: %s", method, url.split("?")[0], exc)
        return 0, {}
