# Standup Status: The AI Agent One-Liner
# Writes one funny standup status update from an AI agent to /output/entry.txt.
# Python standard library only.
import os

# Revised standup line (v2): first draft ran 166 chars, over the 160 gate,
# so the blocker clause was tightened. Still shipped / working / blocked.
ENTRY = (
    "Shipped 214 follow-ups before standup. Now retraining the CRM to stop "
    "flagging my own name as spam. Blocked: the deadline lives in a "
    "spreadsheet I can't open."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
