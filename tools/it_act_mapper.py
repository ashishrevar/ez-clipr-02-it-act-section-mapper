#!/usr/bin/env python3
"""Educational IT Act 2000 (Amended 2008) section mapper for incident scenarios."""
import json
from pathlib import Path

SECTIONS = {
    "43": "Penalty and compensation for damage to computer, unauthorized access, or data disruption",
    "65": "Tampering with computer source documents",
    "66": "Computer related offences (dishonestly or fraudulently doing acts under Section 43)",
    "66C": "Punishment for identity theft (fraudulent use of password or unique ID)",
    "66D": "Punishment for cheating by personation by using computer resource",
    "66F": "Punishment for cyber terrorism",
    "67": "Publishing or transmitting obscene material in electronic form",
    "72": "Penalty for breach of confidentiality and privacy",
}


def suggest_sections(keywords: list[str]) -> list[str]:
    kw = " ".join(keywords).lower()
    hits = []
    if any(w in kw for w in ("phishing", "impersonat", "fake bank", "otp")):
        hits.append("66D")
    if any(w in kw for w in ("password", "stolen token", "credential")):
        hits.append("66C")
    if any(w in kw for w in ("defacement", "unauthorized access", "malware", "dos")):
        hits.extend(["43", "66"])
    if "source code" in kw:
        hits.append("65")
    if "confidential" in kw or "privacy" in kw:
        hits.append("72")
    return sorted(set(hits))


if __name__ == "__main__":
    cases = json.loads(Path("samples/scenarios.json").read_text(encoding="utf-8"))
    for c in cases:
        secs = suggest_sections(c["indicators"])
        print(f"{c['id']}: {c['summary']} -> IT Act Sections: {', '.join(secs)}")
        for s in secs:
            print(f"    Sec {s}: {SECTIONS[s]}")
