import os

# Only these six ASCII bytes matter.  Working on bytes is exact for UTF-8:
# every byte of a multi-byte character is >= 128, so it can never be mistaken
# for a bracket, and a BOM or NUL is simply another ignored byte.
BRACKETS = b"()[]{}"
DELETE_OTHERS = bytes(byte for byte in range(256) if byte not in BRACKETS)
MATCHING_OPENER = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {
OPENERS = frozenset((40, 91, 123))


def is_balanced(line):
    """Return True when the brackets on one line nest and close correctly."""
    stack = []
    append = stack.append
    pop = stack.pop
    openers = OPENERS
    matching = MATCHING_OPENER
    # translate() drops every non-bracket in C, so long prose/code lines cost
    # a fast scan and the Python loop only sees actual brackets.  The stack
    # is a plain list, so 10,800-deep nesting needs no recursion.
    for byte in line.translate(None, DELETE_OTHERS):
        if byte in openers:
            append(byte)
        elif not stack or stack[-1] != matching[byte]:
            return False
        else:
            pop()
    return not stack


def split_lines(data):
    """Split on LF only, keeping empty first/last lines.

    A trailing LF ends the last line; it does not start another one, so the
    empty piece after it is dropped exactly once.  An empty file has no
    lines at all.  (splitlines() would wrongly break on VT, FF, U+0085,
    U+2028 and U+2029, which are ordinary characters in this task.)
    """
    if not data:
        return []
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    return lines


def main():
    names = sorted(name for name in os.listdir("/input") if name.endswith(".in"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()

    answers = [b"true" if is_balanced(line) else b"false" for line in split_lines(data)]

    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", name[:-3] + ".out")
    with open(out_path, "wb") as handle:
        if answers:
            handle.write(b"\n".join(answers) + b"\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
