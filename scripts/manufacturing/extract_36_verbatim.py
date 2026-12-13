"""Extract verbatim 36-agent breakdown from Building Body-Based Businesses + locate original 24 principles."""
from __future__ import annotations

import json
import re
import tenant_archive_store

tenant_archive_store.initialize()

with tenant_archive_store._connect() as db:
    ws_id = str(
        db.execute(
            "SELECT workspace_id FROM tenant_conversations GROUP BY workspace_id ORDER BY COUNT(*) DESC LIMIT 1"
        ).fetchone()["workspace_id"]
    )
    c = db.execute(
        "SELECT id, title FROM tenant_conversations WHERE workspace_id=? AND id LIKE 'e7dedff68e%'",
        (ws_id,),
    ).fetchone()
    cid = str(c["id"])

    # Pull m19, m50, m58, m60, m64, m66 + scan later messages m67..635 for any updated 36-agent tables
    msgs = db.execute(
        "SELECT ordinal, role, content FROM tenant_messages WHERE workspace_id=? AND conversation_id=? ORDER BY ordinal ASC",
        (ws_id, cid),
    ).fetchall()

    selected = {}
    later_36 = []
    for m in msgs:
        o = int(m["ordinal"])
        txt = str(m["content"] or "")
        if o in (19, 50, 58, 60, 64, 66):
            selected[f"m{o}"] = txt
        elif o > 66 and ("36" in txt and re.search(r"(?:agent|organ|system|breakdown|table|bionetik|pulse|vera)", txt, re.I)):
            later_36.append({"ord": o, "role": m["role"], "len": len(txt), "head": txt[:350]})

    # Also check conversation 63f8f42789 (Ideal Legal Assistant Prompt) and search for "24 principles" in early chatgpt threads by title/ordinal
    p24_conv = db.execute(
        "SELECT id, title FROM tenant_conversations WHERE workspace_id=? AND id LIKE '63f8f42789%'",
        (ws_id,),
    ).fetchone()
    p24_legal = []
    if p24_conv:
        for m in db.execute(
            "SELECT ordinal, role, content FROM tenant_messages WHERE workspace_id=? AND conversation_id=? ORDER BY ordinal ASC",
            (ws_id, p24_conv["id"]),
        ).fetchall():
            p24_legal.append({"ord": m["ordinal"], "role": m["role"], "content": str(m["content"] or "")[:4000]})

    # Search for any conversation whose title mentions "24" or "assistant" or "principles" or "prompt"
    cand_p24 = db.execute(
        """SELECT id, title, platform, message_count, created_at FROM tenant_conversations
           WHERE workspace_id=? AND platform='chatgpt'
             AND (LOWER(title) LIKE '%principle%' OR LOWER(title) LIKE '%ideal%' OR LOWER(title) LIKE '%assistant%' OR LOWER(title) LIKE '%prompt%' OR LOWER(title) LIKE '%24%')
           ORDER BY created_at ASC LIMIT 40""",
        (ws_id,),
    ).fetchall()

    print(json.dumps({
        "conv_id": cid,
        "title": c["title"],
        "selected": selected,
        "later_36_count": len(later_36),
        "later_36": later_36[:20],
        "p24_legal": p24_legal,
        "cand_p24_titles": [dict(r) for r in cand_p24],
    }, ensure_ascii=False, indent=2))
