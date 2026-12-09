"""Write the 72-Hour Zero-Capital $500 Playbook to /output/entry.txt.

Pure Python 3 standard library. The playbook is one tight, followable plan:
a priced Shopify speed-fix service sold to named buyers on named platforms.
"""
import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 1000

SECTIONS = [
    "72-HOUR $500 PLAYBOOK: SHOPIFY SPEED FIX",
    "Offer: 24-hour Shopify speed fix, $125 flat per store. 4 stores = $500.",
    "Buyer: Shopify owners whose slow store (over 3s) loses sales.",
    "Find them on Upwork: search 'Shopify speed optimization', apply to 10 jobs; "
    "on r/shopify answer 'slow store' posts.",
    "Hours 0-8: build a free audit: paste a store URL into PageSpeed Insights, "
    "have your AI assistant list the 5 slowest fixes.",
    "Send this on Upwork and Reddit: 'Hi, your store loads in 4.2s. I fix Shopify "
    "speed in 24h, $125 flat, paid only when PageSpeed shows under 2.5s. "
    "Want the free audit?'",
    "Hours 8-32: deliver job 1. AI writes the fix (lazy-load images, drop 2 "
    "unused apps, defer scripts); test on a duplicate theme, send before/after "
    "PageSpeed proof plus a Stripe payment link. Collect $125.",
    "Hours 32-56: repeat the checklist for jobs 2-3. Collect $250.",
    "Hours 56-72: deliver job 4, collect $125. Total: 4 x $125 = $500.",
    "Zero upfront: Upwork, Reddit, PageSpeed Insights and Stripe are all free.",
]


def build_playbook():
    """Assemble the playbook from its sections, one line per section."""
    return "\n".join(SECTIONS) + "\n"


def validate_playbook(text):
    """Enforce the competition gate before anything is written."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("playbook must be 1-%d chars, got %d"
                         % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("playbook must not be whitespace-only")
    text.encode("utf-8")  # raises if not valid UTF-8
    return text


def write_playbook(text, output_path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(output_path, 0o644)  # grader needs world-readable output
    return output_path


def main():
    text = validate_playbook(build_playbook())
    path = write_playbook(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
