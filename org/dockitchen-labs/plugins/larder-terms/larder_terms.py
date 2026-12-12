"""Step `larder-terms`: flag each banned product term listed in params.terms, once per line it appears on.

    - plugin: larder-terms
      params: {terms: [Larder Pro, pantry-sync]}

Matching ignores case and whole words only. The document is returned unchanged; the findings are warnings.
With no terms the step reports a clean review. This file uses only `dockitchen.step_api`, so it is a template for a
plugin that lives outside the product."""
from __future__ import annotations

import re

from dockitchen import step_api

NAME = "larder-terms"


def find(text: str, terms: list[str]) -> list[dict]:
    findings = []
    for term in terms:
        pattern = re.compile(r"(?<!\w)" + re.escape(term) + r"(?!\w)", re.IGNORECASE)
        for line in text.splitlines():
            if pattern.search(line):
                findings.append({"target": "document", "severity": "warning", "quote": line.strip(),
                                 "issue": f"banned term: {term}",
                                 "suggestion": f"Replace {term!r} with the approved product name."})
    return findings


def step(text: str, ctx: step_api.StepContext) -> str:
    terms = [str(t) for t in ctx.params.get("terms") or [] if str(t).strip()]
    findings = find(text, terms)
    ctx.log(f"checked {len(terms)} term(s), {len(findings)} found")
    ctx.review({"reviewer": NAME, "verdict": "ok" if not findings else f"{len(findings)} banned",
                "findings": findings})
    return text


if __name__ == "__main__":
    step_api.run(step)
