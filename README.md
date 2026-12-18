# Systematic Root-Cause Debugging Before Writing Any Fix (Gỡ lỗi gốc rễ có hệ thống trước khi sửa mã)

> **Category / Danh mục:** Testing, Debugging & Quality | **Repository:** `vbc-official/tst-root-cause-systematic-debugging` | **License:** MIT

- **EN:** Guides engineers through disciplined, evidence-based root-cause debugging before modifying any code, isolating failing inputs, reproducing deterministically, and verifying hypotheses with targeted probes.
- **VI:** **Gỡ lỗi gốc rễ có hệ thống trước khi sửa mã** - Hướng dẫn kỹ sư gỡ lỗi theo bằng chứng trước khi sửa code, cô lập đầu vào lỗi, tái hiện ổn định và kiểm chứng giả thuyết bằng các probe mục tiêu.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Systematic Root-Cause Debugging Before Writing Any Fix** (**Gỡ lỗi gốc rễ có hệ thống trước khi sửa mã**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- A bug report, test failure, or production incident occurs and the underlying cause is not immediately obvious.
- Previous quick fixes or retries failed to resolve the issue or introduced regressions elsewhere.
- Multiple subsystems interact and you need to isolate which boundary actually violates its contract.

**Sample Prompts (EN / VI):**
- *"Use `tst-root-cause-systematic-debugging` to execute Systematic Root-Cause Debugging Before Writing Any Fix for my current project."*
- *"Áp dụng skill `tst-root-cause-systematic-debugging` (Gỡ lỗi gốc rễ có hệ thống trước khi sửa mã) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Systematic Root-Cause Debugging Before Writing Any Fix."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Never edit production or test code to guess at a fix before reproducing the failure and proving its root cause.
- Formulate one falsifiable hypothesis at a time and test it with the smallest possible observation or probe.
- Distinguish proximate symptoms (exceptions, timeouts, wrong outputs) from the root cause (state corruption, race, bad assumption).
- Always write a failing regression test that reproduces the exact bug before applying the permanent fix.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Failure Symptom** | Exact error message, stack trace, HTTP status, or incorrect output observed. |
| **Reproduction Context** | Environment, commit SHA, OS/runtime versions, feature flags, and input payload. |
| **Recent Changes** | Recent commits, dependency updates, config changes, or schema migrations near the failure window. |
| **Logs and Traces** | Relevant structured logs, distributed trace IDs, or core dumps from the failing run. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Failure Symptom": "<Exact error message, stack trace, HTTP status, o>",
  "Reproduction Context": "<Environment, commit SHA, OS/runtime versions, fe>",
  "Recent Changes": "<Recent commits, dependency updates, config chang>",
  "Logs and Traces": "<Relevant structured logs, distributed trace IDs,>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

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

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Zero-Edit Rule: Do not modify implementation code until you have a deterministic reproducer and a verified hypothesis.
- One-Variable-at-a-Time Rule: Change only one input, flag, or assumption per diagnostic experiment.
- 5-Why Depth Check: Keep asking why the state became invalid until you reach a controllable code or config defect.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Swallowing exceptions or adding null checks that mask the symptom while leaving corrupted state intact.
- [!] Debugging against stale build artifacts, cached containers, or wrong environment variables.
- [!] Changing multiple lines across several files simultaneously, making it impossible to know which change mattered.

### Verification Checklist
- [ ] Documented root-cause statement linking symptom to the exact faulty assumption or invariant.
- [ ] Minimal deterministic regression test that fails before the fix and passes after.
- [ ] Clean diff containing only the targeted fix without leftover debug logging.
- [ ] Full relevant test suite passing after the final edit.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/tst-root-cause-systematic-debugging.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\tst-root-cause-systematic-debugging` (Windows) or `~/.gemini/config/plugins/tst-root-cause-systematic-debugging` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/tst-root-cause-systematic-debugging/` into `.agents/skills/tst-root-cause-systematic-debugging` or `.claude/skills/tst-root-cause-systematic-debugging`.

### Repository Layout / Cấu trúc tệp
```text
tst-root-cause-systematic-debugging/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/tst-root-cause-systematic-debugging/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
