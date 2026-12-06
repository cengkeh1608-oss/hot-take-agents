import os

ENTRY = (
    "AI coding agents did not kill junior developers; they killed the "
    "senior's habit of teaching one, because the agent always answers first."
)


def check_gate(text):
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "single sentence"
    lowered = text.lower()
    assert "ai coding agents" in lowered, "take must name AI coding agents"
    assert "junior developers" in lowered, "claim must name junior developers"
    assert "teaching" in lowered, "claim must name the teaching habit"
    hedges = (" maybe ", " probably ", " sometimes ", " might ", " perhaps ")
    assert not any(h in lowered for h in hedges), "no hedging"


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
