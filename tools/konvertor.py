"""Ishlatish: python konvertor.py data.txt tozalangan.txt  ->  data.jsonl"""
import json, re, sys

def tool(name, desc, props):
    return {"type": "function", "function": {"name": name, "description": desc, "parameters": {
        "type": "object", "required": list(props),
        "properties": {k: {"type": "string", "description": v} for k, v in props.items()}}}}

TOOLS = [
    tool("send_message", "Kontaktga xabar yuboradi", {"to": "Qabul qiluvchi ismi", "text": "Xabar matni"}),
    tool("delete_file", "Faylni o'chiradi", {"path": "Fayl nomi yoki yo'li"}),
]
SCHEMA = {t["function"]["name"]: set(t["function"]["parameters"]["required"]) for t in TOOLS}

def convert(block):
    msgs, pending = [], None  # pending: natijasi hali kelmagan asbob
    for line in block:
        kind, value = line[0], line[2:].strip()
        if kind == "A":
            name, *parts = [p.strip() for p in value.split("|")]
            args = dict(p.split("=", 1) for p in parts)
            assert set(args) == SCHEMA[name], line
            msgs.append({"role": "assistant", "content": "", "tool_calls": [
                {"type": "function", "function": {"name": name, "arguments": args}}]})
            pending = name
        elif kind == "T":
            assert pending, line
            msgs.append({"role": "tool", "name": pending, "content": value})
            pending = None
        elif kind == "S" and pending:  # eski format: "yo'q" -> asbob rad etildi
            msgs.append({"role": "tool", "name": pending, "content": "rad etildi"})
            pending = None
        elif kind in "SJ":
            msgs.append({"role": "user" if kind == "S" else "assistant", "content": value})
        else:
            raise ValueError(line)
    return {"messages": msgs, "tools": TOOLS}

rows, seen = [], set()
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8-sig").read()
    for raw in re.split(r"(?m)^---\s*$", text):
        block = [l.strip() for l in raw.splitlines() if l.strip()]
        if block and tuple(block) not in seen:
            seen.add(tuple(block))
            rows.append(convert(block))

with open("data.jsonl", "w", encoding="utf-8") as f:
    for row in rows:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
print(len(rows), "ta misol -> data.jsonl")
