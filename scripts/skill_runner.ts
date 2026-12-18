import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
