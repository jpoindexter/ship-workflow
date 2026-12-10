---
name: ship-workflow
description: Carry one or more engineering tasks from the user's request through the applicable planning, implementation, verification and review steps. Use for features, fixes, migrations, technical plans and reviews.
---

# Ship Workflow

## One invocation for a list of tasks

Take the work from the text following the skill name. Accept one task, a sentence, a list or issue links. Resolve references from the current conversation or project when clear. If no target can be identified, ask which task to run.

- Keep every requested outcome and any limits attached to it. Group related parts of one user journey. For separate tasks, keep the user's order unless a dependency requires a different sequence.
- Choose Light, Standard or Deep per outcome. For implementation, move through Plan, Build, Verify and Review below without waiting for another invocation between stages or items. Use the relevant installed specialist skills and required project checks as you reach them. For plan-only or review-only items, deliver the requested plan or findings and leave the target unchanged.
- If an item needs missing input or permission, name what would unblock it and continue independent items. Preserve dependencies and existing approval checkpoints. The word “ship” by itself does not authorize a push, merge, deployment or external update.
- Finish with one short result per requested outcome. Include the check actually run or the remaining blocker. Reuse shared checks when they cover more than one item.

Start with the task the user authorized. A request for a plan ends at a plan. A request for review ends with findings. Use the project's normal approval checkpoints. Use existing Factory stages, Claude workflows or team conventions where present. This skill works on its own too.

## Choose the host and learn

When host choice matters or the user says “learn”, use [the local host comparison](references/host-learning.md) before choosing an approach and after checking the result. Read comparable project outcomes, favor an available host that can run the acceptance check, and record observed results within the requested scope. The same invocation continues the work. A recommendation alone never launches another host.

For a question about ownership, callers or dependencies, query the project's existing Graphify graph first when available. Run `graphify query "symbol or relationship" --budget 600` from that repository and confirm the candidate against current source. With a missing, stale or unhelpful graph, use direct search. Keep indexing project-scoped and local. A hosted extraction, upload or paid rebuild needs separate authorization. A small known change can go directly to its source.

## Set the cost of a wrong answer

- **Light** — One known owner, easy reversal, clear result. Inspect a working neighbor, make the smallest change and operate the changed control or command. No planning document is necessary.
- **Standard** — A feature, a reproducible defect or a change crossing a boundary. Trace the entry point, owner and consumer. Before editing, state the user's action, expected effect, believable wrong result and the nearby thing that must remain unchanged.
- **Deep** — Shared identity, data loss, a costly migration, or two failed attempts that depend on the same assumption. Name the most expensive assumption. Predict an observation that separates two explanations and make that observation before attempting another fix. Exercise recovery on an owned fixture. Ask an independent reviewer to challenge a consequential claim when authorized. Identify self-checks honestly.

## Work one journey

1. **Plan.** Find the feature in the project's verification map and reuse its fixture and driver. If no map exists, put one row in the existing issue or test guide. Record the user action, what you can read back, and the environment the claim requires. Use [the template](references/journey.md) when helpful.
2. **Build.** Change the existing owner. For recurring mistakes, first change the data model or API so the wrong operation is difficult to express. For example, scope an edit to a document before resolving a layer ID. If valid uses still exist, prefer a narrow type, lint diagnostic naming the replacement, or a regression check at the boundary. Keep useful rationale. A new universal ban requires a real universal constraint.
3. **Verify.** Reproduce the reported failure when practical. Drive the normal entry point with disposable data and read the effect independently. Test one protected neighbor. For persistence, reopen in a fresh consumer. For an agent edit, score target display, submitted identity, applied mutation and persistence separately. A scripted responder proves only the portion downstream of its response.
4. **Review.** Compare against the original request and the first plausible wrong result. For a simplification, include moved and added helpers in the comparison. Look for eliminated decisions, state owners and dependencies. Use one review and at most one follow-up to check material fixes in the Factory workflow. Project-required checks still apply. Stop once the outcome is observed and in-scope problems are resolved.
5. **Leave a receipt.** Record revision or artifact, fixture, exact action, observed effect, unaffected control and untested boundary. Reference existing evidence. Avoid archiving private content or producing a parallel reporting system.

## Escalate only where evidence earns it

For interaction bugs that depend on action order, generate short legal action sequences against an independent model of expected behavior. Capture the seed and reduce a failing sequence to a replayable example. Stop when one focused regression covers the demonstrated issue. Consider TLA+ for a costly state-transition or interleaving question, or Lean for an explicit mathematical property. Name the invariant, bounds and connection to implementation. Always exercise the implementation itself.

Prefer an existing CLI, browser driver, simulator or signed app harness. Use the actual runtime named in the claim. Extend a driver only when a repeatable user action cannot be observed. On repeated corrections, demonstrate the guard rejecting the known bad case and accepting a legitimate neighbor before keeping it.

Parallelize only independently owned work with permission. Keep a single owner of shared GUI input. Use existing flag or rollback mechanisms where risk warrants them. Uploading data, sending messages, deploying, merging, deleting, spending money or publishing requires its own authority. Leave automatic merge and release disabled unless explicitly commissioned.

For a pilot, compare similar tasks by time to a verified result, rework, reviewer minutes and escaped defects. Record missing baselines. Reduce ceremony if the extra effort does not catch failures or shorten feedback.

If you already use [Cursor’s original pstack](https://github.com/cursor/plugins/tree/main/pstack), consult its `blast-radius`, `principle-attack-the-premise` or `maintain-verification-skill` technique at the decision it improves. Keep a client's manual-only settings and human checkpoints intact. Project verification maps and host workflows supply local commands.

## Ship a reviewed branch

When a Git push is requested, inspect the remote, branch, merge base, scoped diff and outgoing commits. Commit just the intended files. Record the full commit ID that was verified. Push the exact commit to its matching topic branch and read the branch ID back from the push destination. Use the repository's existing process for protected branches. An uncertain push needs a readback before retry. A matching remote commit proves delivery to Git, with acceptance, merge, CI and release reported separately. If GitHub Actions are prohibited, verify repository settings or applicable workflows before pushing. If that cannot be established, keep the commit local.

For faster delivery, assign one owner per independent slice, share a build across checks only when the artifact and revision match, and hand off one short receipt on the existing ticket. Avoid restarts for cosmetic findings. Escalate promptly if a shared state owner, a changing acceptance criterion or an unreproducible failure invalidates the plan.
