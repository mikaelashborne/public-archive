#!/usr/bin/env python3
import json
from pathlib import Path

rows = [json.loads(line) for line in Path("mirror/field-posts.ndjson").read_text().splitlines() if line.strip()]
for row in rows:
    print(f"{row['posted_at']} {row['platform']} {row['user']} {row['device_nonce']}")