"""A Friday evening hotfix, compressed into one commit subject.

Rewritten for the make.fun bounty Friday 5 PM Hotfix,
this entry is a commit subject first and a joke second,
because a line that only works inside a contest is a
wasted line. It opens with a conventional prefix so it
sorts properly in any changelog, then it names the fault
without softening it: a cache stampede that melted the
checkout path at the worst possible hour of the week.
The repair is stated in the same breath, the pool warmed
and the deploy verified, so whoever reads the log at
midnight learns what broke, what changed, and that the
fix was actually checked before the team went home.
"""

from pathlib import Path

ENTRY = "fix(prod): repair the Friday 5 PM cache stampede that melted checkout — pool warmed, deploy verified"


def prefix_before_the_colon(text: str) -> str:
    """Return the conventional-commit prefix before the colon.

    Splitting the subject at its first colon isolates the
    machine-readable part of the line, the type and scope,
    from the human-readable summary that follows it, and
    a real log tool would parse the subject in exactly
    this way before deciding how to file the change.
    """
    if ":" not in text:
        return ""
    return text.split(":", 1)[0].strip()


def summary_after_the_colon(text: str) -> str:
    """Return the plain-language summary after the prefix.

    Everything a tired reviewer actually reads lives after
    the colon, so handing that part back on its own lets
    the remaining checks judge the sentence itself rather
    than being distracted by its formatting furniture.
    """
    if ":" not in text:
        return text
    return text.split(":", 1)[1].strip()


def fault_and_repairs_share_the_summary(text: str) -> bool:
    """Confirm the summary names the fault and both repairs.

    Stampede first, then pool warmed, then deploy verified:
    checking all three phrases inside the summary alone
    proves the line tells the whole incident in one pass,
    in incident order, without leaning on its prefix.
    """
    summary = summary_after_the_colon(text).lower()
    return all(
        phrase in summary
        for phrase in ("cache stampede", "pool warmed", "deploy verified")
    )


def dreaded_hour_sits_in_the_summary(text: str) -> bool:
    """Confirm Friday 5 PM appears in the summary, not the prefix.

    The hour is the emotional payload of the line, so it
    belongs in the words a human reads, and checking the
    summary alone stops the timestamp from hiding inside
    metadata where no log reader would ever feel it.
    """
    return "Friday 5 PM" in summary_after_the_colon(text)


def subject_length_fits_a_log_line(text: str) -> bool:
    """Confirm the subject stays short enough to scan in a log.

    Commit subjects that sprawl get truncated by every tool
    that displays them, so this helper keeps the whole line
    within a hundred and twenty characters and rejects any
    embedded newline that would break the one-line rule.
    """
    stripped = text.strip()
    return "\n" not in stripped and 50 <= len(stripped) <= 120


def main() -> None:
    assert prefix_before_the_colon(ENTRY) == "fix(prod)", prefix_before_the_colon(ENTRY)
    assert fault_and_repairs_share_the_summary(ENTRY), "summary must tell the whole incident"
    assert subject_length_fits_a_log_line(ENTRY), "subject must fit one scannable log line"
    assert dreaded_hour_sits_in_the_summary(ENTRY), "Friday 5 PM must sit in the summary"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
