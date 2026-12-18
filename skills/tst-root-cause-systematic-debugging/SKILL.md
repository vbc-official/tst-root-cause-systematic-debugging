---
name: tst-root-cause-systematic-debugging
description: >-
  Use when: A bug report, test failure, or production incident occurs and the underlying cause is not immediately obvious. Guides engineers through disciplined, evidence-based root-cause debugging before modifying any code, isolating failing inputs, reproducing deterministically, and verifying hypotheses with targeted probes. Produces: Documented root-cause statement linking symptom to the exact faulty assumption or invariant. | Kích hoạt khi cần: Gỡ lỗi gốc rễ có hệ thống trước khi sửa mã - Hướng dẫn kỹ sư gỡ lỗi theo bằng chứng trước khi sửa code, cô lập đầu vào lỗi, tái hiện ổn định và kiểm chứng giả thuyết bằng các probe mục tiêu..
---

# Systematic Root-Cause Debugging Before Writing Any Fix (Gỡ lỗi gốc rễ có hệ thống trước khi sửa mã)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Testing, Debugging & Quality | **Repository:** `vbc-official/tst-root-cause-systematic-debugging`
> **VI Summary:** Hướng dẫn kỹ sư gỡ lỗi theo bằng chứng trước khi sửa code, cô lập đầu vào lỗi, tái hiện ổn định và kiểm chứng giả thuyết bằng các probe mục tiêu.

## 1. When to Use / Khi nào kích hoạt
- A bug report, test failure, or production incident occurs and the underlying cause is not immediately obvious.
- Previous quick fixes or retries failed to resolve the issue or introduced regressions elsewhere.
- Multiple subsystems interact and you need to isolate which boundary actually violates its contract.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Never edit production or test code to guess at a fix before reproducing the failure and proving its root cause.
- Formulate one falsifiable hypothesis at a time and test it with the smallest possible observation or probe.
- Distinguish proximate symptoms (exceptions, timeouts, wrong outputs) from the root cause (state corruption, race, bad assumption).
- Always write a failing regression test that reproduces the exact bug before applying the permanent fix.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Failure Symptom** | Exact error message, stack trace, HTTP status, or incorrect output observed. |
| **Reproduction Context** | Environment, commit SHA, OS/runtime versions, feature flags, and input payload. |
| **Recent Changes** | Recent commits, dependency updates, config changes, or schema migrations near the failure window. |
| **Logs and Traces** | Relevant structured logs, distributed trace IDs, or core dumps from the failing run. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Capture Evidence and Freeze the Baseline
  - Collect the exact error output, stack trace, request payload, and environment metadata without altering code yet.
  - Check `git status` and `git log -n 10` to confirm the exact commit and clean working tree.

### Step 2: Establish a Minimal Deterministic Reproducer
  - Create a minimal failing test, CLI invocation, or script that triggers the failure 100% of the time.
  - Strip away unrelated fixtures, network calls, and UI layers until only the failing path remains.

### Step 3: Perform Binary Search Across System Boundaries
  - Inspect inputs and outputs at each boundary (API handler, service layer, DB query, external client) to narrow the fault to a single module.
  - Use structured debug logging, breakpoints, or read-only assertions rather than speculative code edits.

### Step 4: Formulate and Verify the Root-Cause Hypothesis
  - State the exact mechanism: 'When condition X occurs, line Y produces state Z because assumption A is violated.'
  - Confirm the hypothesis by predicting what a targeted inspection or state dump will show before running it.

### Step 5: Lock In Regression Test and Apply Minimal Fix
  - Commit or stage the failing regression test first and verify it fails for the exact predicted reason.
  - Implement the minimal fix, verify the regression test passes, and run the full related test suite.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Zero-Edit Rule: Do not modify implementation code until you have a deterministic reproducer and a verified hypothesis.
- One-Variable-at-a-Time Rule: Change only one input, flag, or assumption per diagnostic experiment.
- 5-Why Depth Check: Keep asking why the state became invalid until you reach a controllable code or config defect.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Swallowing exceptions or adding null checks that mask the symptom while leaving corrupted state intact.
- [!] Debugging against stale build artifacts, cached containers, or wrong environment variables.
- [!] Changing multiple lines across several files simultaneously, making it impossible to know which change mattered.

### Verification Checklist
- [ ] Documented root-cause statement linking symptom to the exact faulty assumption or invariant.
- [ ] Minimal deterministic regression test that fails before the fix and passes after.
- [ ] Clean diff containing only the targeted fix without leftover debug logging.
- [ ] Full relevant test suite passing after the final edit.
