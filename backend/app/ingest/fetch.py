"""Polite cached fetcher: robots.txt, 1 req/sec, retries with backoff, failure log."""
import hashlib
import json
import time
from pathlib import Path
from urllib import robotparser
from urllib.parse import urlparse

import httpx

USER_AGENT = "BankSaathiBot/0.1 (educational RAG project; respects robots.txt)"
RAW_DIR = Path(__file__).resolve().parents[3] / "data" / "raw"
FAILED_LOG = RAW_DIR.parent / "failed_urls.jsonl"
MIN_INTERVAL = 1.0


class Fetcher:
    def __init__(self, raw_dir: Path = RAW_DIR) -> None:
        self.raw_dir = raw_dir
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.client = httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=30, follow_redirects=True)
        self._last = 0.0
        self._robots: dict[str, robotparser.RobotFileParser | None] = {}

    def path_for(self, url: str) -> Path:
        return self.raw_dir / hashlib.sha256(url.encode()).hexdigest()

    def _allowed(self, url: str) -> bool:
        p = urlparse(url)
        base = f"{p.scheme}://{p.netloc}"
        if base not in self._robots:
            rp = robotparser.RobotFileParser()
            try:
                r = self.client.get(base + "/robots.txt")
                rp.parse(r.text.splitlines() if r.status_code == 200 else [])
                self._robots[base] = rp
            except httpx.HTTPError:
                self._robots[base] = None  # unreachable robots => allow
        rp = self._robots[base]
        return True if rp is None else rp.can_fetch(USER_AGENT, url)

    def _log_fail(self, url: str, reason: str) -> None:
        with FAILED_LOG.open("a") as f:
            f.write(json.dumps({"url": url, "reason": reason, "at": time.time()}) + "\n")

    def get(self, url: str) -> bytes | None:
        cache = self.path_for(url)
        if cache.exists():
            return cache.read_bytes()
        if not self._allowed(url):
            self._log_fail(url, "disallowed by robots.txt")
            return None
        for attempt in range(3):
            wait = MIN_INTERVAL - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                r = self.client.get(url)
                r.raise_for_status()
                cache.write_bytes(r.content)
                return r.content
            except httpx.HTTPError as e:
                if attempt == 2:
                    self._log_fail(url, repr(e))
                    return None
                time.sleep(2 ** attempt * 2)
        return None
