#!/usr/bin/env python3
"""Python runner and input validator for tst-root-cause-systematic-debugging."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "101",
  "slug": "tst-root-cause-systematic-debugging",
  "title": "Systematic Root-Cause Debugging Before Writing Any Fix",
  "description": "Guides engineers through disciplined, evidence-based root-cause debugging before modifying any code, isolating failing inputs, reproducing deterministically, and verifying hypotheses with targeted probes.",
  "category": "Testing, Debugging & Quality",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Failure Symptom",
      "detail": "Exact error message, stack trace, HTTP status, or incorrect output observed."
    },
    {
      "field": "Reproduction Context",
      "detail": "Environment, commit SHA, OS/runtime versions, feature flags, and input payload."
    },
    {
      "field": "Recent Changes",
      "detail": "Recent commits, dependency updates, config changes, or schema migrations near the failure window."
    },
    {
      "field": "Logs and Traces",
      "detail": "Relevant structured logs, distributed trace IDs, or core dumps from the failing run."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Capture Evidence and Freeze the Baseline",
      "actions": [
        "Collect the exact error output, stack trace, request payload, and environment metadata without altering code yet.",
        "Check `git status` and `git log -n 10` to confirm the exact commit and clean working tree."
      ]
    },
    {
      "stepTitle": "Establish a Minimal Deterministic Reproducer",
      "actions": [
        "Create a minimal failing test, CLI invocation, or script that triggers the failure 100% of the time.",
        "Strip away unrelated fixtures, network calls, and UI layers until only the failing path remains."
      ]
    },
    {
      "stepTitle": "Perform Binary Search Across System Boundaries",
      "actions": [
        "Inspect inputs and outputs at each boundary (API handler, service layer, DB query, external client) to narrow the fault to a single module.",
        "Use structured debug logging, breakpoints, or read-only assertions rather than speculative code edits."
      ]
    },
    {
      "stepTitle": "Formulate and Verify the Root-Cause Hypothesis",
      "actions": [
        "State the exact mechanism: 'When condition X occurs, line Y produces state Z because assumption A is violated.'",
        "Confirm the hypothesis by predicting what a targeted inspection or state dump will show before running it."
      ]
    },
    {
      "stepTitle": "Lock In Regression Test and Apply Minimal Fix",
      "actions": [
        "Commit or stage the failing regression test first and verify it fails for the exact predicted reason.",
        "Implement the minimal fix, verify the regression test passes, and run the full related test suite."
      ]
    }
  ],
  "rules": [
    "Zero-Edit Rule: Do not modify implementation code until you have a deterministic reproducer and a verified hypothesis.",
    "One-Variable-at-a-Time Rule: Change only one input, flag, or assumption per diagnostic experiment.",
    "5-Why Depth Check: Keep asking why the state became invalid until you reach a controllable code or config defect."
  ],
  "pitfalls": [
    "Swallowing exceptions or adding null checks that mask the symptom while leaving corrupted state intact.",
    "Debugging against stale build artifacts, cached containers, or wrong environment variables.",
    "Changing multiple lines across several files simultaneously, making it impossible to know which change mattered."
  ],
  "checklist": [
    "Documented root-cause statement linking symptom to the exact faulty assumption or invariant.",
    "Minimal deterministic regression test that fails before the fix and passes after.",
    "Clean diff containing only the targeted fix without leftover debug logging.",
    "Full relevant test suite passing after the final edit."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
