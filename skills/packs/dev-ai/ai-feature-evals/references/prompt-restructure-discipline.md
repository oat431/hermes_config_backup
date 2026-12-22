# Changing a prompt safely

**Layout alone changes behaviour.** A prompt got new headings and every rule stayed word for word. The model still became more careful, and on the hardest case it only asked back.

## Steps

1. The prompt is in Git, and the change is a commit of its own.
2. Decide: new layout, or new rules? **Never both at once.**
3. For a new layout, copy the rules word for word. Better wording is a change of behaviour. Headings in another language than the rules are fine.
4. Check that no line got lost. Don't trust the eye, least of all with Thai text:

```python
from pathlib import Path
old, new = (Path(p).read_text(encoding="utf-8") for p in ("prompt.old.txt", "prompt.new.txt"))
for line in filter(None, map(str.strip, old.splitlines())):
    if line not in new:
        print("missing:", line)
```

5. Run the whole eval set, the shaky cases two or three times.
6. Compare the **answers**, not only pass or fail. A case can pass and be worse.

## Too careful afterwards

Strict rules make a model ask back although it has the facts. Don't soften the rules. Add one line at the end:

> ถ้าลูกค้าอ้างถึงสินค้าก่อนหน้าแบบกำกวม (เช่น "ตัวสีแดงเมื่อกี้") ให้แสดงราคาและสต็อกของสินค้าที่ตรงกันทุกตัว พร้อมถามว่าหมายถึงตัวไหน อย่าถามกลับโดยไม่ให้ข้อมูล

In short: show what you know, then ask.

## Don't copy an agent's soul into a chatbot

A soul has routing, tools and memory. A bot that answers one message has none of them, and the text only confuses it. Take the order from it: who it is, numbered rules, the data, one closing line.
