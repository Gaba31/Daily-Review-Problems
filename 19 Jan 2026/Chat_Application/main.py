import re

banned = [r"\bbrijeshgaba\b", r"\brushikeshkasav\b", r"\bi will kill you\b", r"i i will not leave you"]
history = []

def normalize(text):
    text = text.lower()
    text = text.replace("@", "a").replace("1", "i").replace("3", "e")
    text = re.sub(r"[^a-z0-9\s]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def scan(normalized):
    return [rule for rule in banned if re.search(rule, normalized)]

def moderate(msg):

    if re.search(r"\bxxx\b", msg, re.IGNORECASE):
        report = {"raw": msg, "normalized": msg, "hits": [], "action": "Invalid"}
        history.append(report)
        return report

    norm = normalize(msg)
    hits = scan(norm)

    action = "Allow"
    if hits:
        for x in banned:
            if x in hits[0]:
                action = "Block"

        if action == "Allow":
            action = "Flag"

    report = {"raw": msg, "normalized": norm, "hits": hits, "action": action}
    history.append(report)
    return report


print(moderate("brijeshgaba"))
print(moderate("bast@@rd mtafa!!!!!!!!!!@@@"))
print(moderate("I will k1ll you"))
print(moderate("rushikeshkasav"))
print(moderate("S@tishKumar"))
print(moderate(" random.txt"))
print(moderate("x"))
print(moderate("xxxxx"))
print(moderate("brijeshgaba XXX Gaba"))
print(f"Maintaining Hiostory -> {history}")
print("")
