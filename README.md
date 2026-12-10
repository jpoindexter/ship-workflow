# Ship Workflow

A small engineering skill for teams working with coding agents. Pick one user journey, name a result that could *look* correct while being wrong, then run the shortest check that can tell the difference.

**[Download the standalone HTML field guide](https://raw.githubusercontent.com/jpoindexter/ship-workflow/main/docs/index.html)** and open the saved file in your browser. The guide, decision aid and practice exercise work offline. On GitHub you can also open [the HTML file](docs/index.html) and select **Download raw file**.

**Upstream project** · [Cursor’s original pstack plugin](https://github.com/cursor/plugins/tree/main/pstack). This independently authored companion can be used alongside it or on its own. The workflow below integrates pstack techniques with Factory planning, verification and review.

## Invoke it once

In Codex, type `$ship-workflow` followed by the work. In Claude Code, type `/ship-workflow` followed by the same request. Here is a request you can paste into Codex.

```text
$ship-workflow Fix the CSV header, verify that quoted commas survive export, and review the importer without changing it.
```

A numbered list works too. The agent selects the depth for each outcome, uses relevant skills during the work, and reports what it verified. If an item is blocked, independent items can still finish.

## Learn which host works for this project

Try `$ship-workflow Learn from this fix. Trace the export path, repair the missing header and verify it by reopening the CSV.` Use `/ship-workflow` in Claude Code. The same command checks comparable local outcomes when host choice matters, uses an existing Graphify graph for relationship questions, and continues the requested work. To inspect history without adding a run, ask it to compare prior Standard fixes in this project. [How host selection and local recording work](skills/ship-workflow/references/host-learning.md).

## Start in five minutes

1. Read the [skill](skills/ship-workflow/SKILL.md). Choose Light, Standard or Deep based on the cost of a wrong answer.
2. Run the packing-list exercise in the guide. Both lists have an item called Cable. See how a successful save can still change its neighbor.
3. Use [one map row](skills/ship-workflow/references/journey.md) for a feature you are already changing. Put it beside the team's existing checks.

## Install on one project

Clone the repository beside your project. From the project's root, run the following for Codex on macOS or Linux. For Claude Code, change the destination to `.claude/skills`. Skip installation entirely if you prefer to link to the skill from a team guide.

```sh
git clone https://github.com/jpoindexter/ship-workflow.git ../ship-workflow
(
  set -eu
  source_dir=../ship-workflow/skills/ship-workflow
  dest=.agents/skills/ship-workflow
  mkdir -p "$(dirname "$dest")"
  # mkdir fails safely if a skill already owns this name.
  mkdir "$dest"
  cp -R "$source_dir/." "$dest/"
)
```

Open a new agent session and ask it to use `ship-workflow` on one issue. For cross-project use, choose a user skill directory supported by your client. If the name already exists, compare both versions and back up the existing directory before deliberately adopting an update. The upstream Cursor plugin and Factory skills are optional. No token, service, CI or automatic release setup is required.

## Get a change onto GitHub

Use one ticket, one branch and the smallest functional slice. Identify the remote and base, inspect all outgoing commits and files, run the project's focused check, and record the full ID of the commit you reviewed. If policy forbids Actions, confirm that pushing this branch cannot trigger a workflow. A local push option cannot disable remote workflows.

From the project checkout, after a push has been authorized, use the helper from your cloned copy of Ship Workflow. Substitute the actual branch, remote name and the **previously recorded** full hash. Passing a freshly computed HEAD would skip the comparison against what you reviewed.

```sh
../ship-workflow/bin/push-reviewed origin codex/fix-export "$reviewed_commit"
```

Set `reviewed_commit` to the recorded full ID first. The helper requires a clean working tree and a matching current topic branch. It refuses the default branch and an unknown remote default. It pushes a single explicit ref without force or tags and compares the remote branch with the recorded hash. It preserves Git hooks. It never stages, commits, merges or releases. For empty repositories bootstrap the default branch separately. If your team requires a PR, use its normal review process after the push.

## Fit with existing practices

| Existing stage | What this adds |
| --- | --- |
| Factory Plan or technical design | A named false success, protected neighbor and testable promise |
| Factory Verify or implementation | One journey through the real entry point, plus a way to read back the effect |
| Factory Review or peer review | An independent challenge when risk warrants it, an evidence gap, and a stopping point |

The [guide](docs/index.html) also covers cross-project examples, repeated corrections, property tests, formal methods, pilot measurement and when to leave a change alone. The interactive exercise is deliberately small. It demonstrates the verification method and retains its state within a browser tab when served over HTTP. It doesn't benchmark a production app.

## Sources and license

This independent implementation draws on [Lauren Tan’s talk](https://ai.engineer/talks/O_zcc6Xl12g-all-code-is-slop-except-mine), [Cursor’s pstack](https://github.com/cursor/plugins/tree/d618077ddf2fa8e8f35e0616b18c8692677a4efb/pstack), [Dex Horthy’s Factory talk](https://ai.engineer/talks/-NFMsM2y0Vk-12-rules-software-factory-that-doesnt-ship) and [Nate Herk’s analysis](https://nate-herk.com/spacex-ai-build-verification-rules). The [field guide](docs/index.html#sources) identifies which ideas informed which decisions. This is an independent project. Original code, examples and prose in this repository are [MIT licensed](LICENSE). The license does not cover third-party talks, slides or upstream material.

Contributions are welcome. Describe the user action, the wrong result your change prevents and the smallest way another person can reproduce it. Please use synthetic examples and keep private recordings and credentials out of contributions.

## Replay the optional browser check

The guide itself has zero external assets or runtime dependencies. The optional [WebKit check](checks/packing.mjs) needs Node 20+ and Playwright. From this checkout, use your existing Playwright installation or run the commands below. The check uses synthetic values in an isolated tab, confirms the faulty example really changes its neighbor, then compares a seeded sequence of edits and reloads to independently tracked counts. A failure prints the seed and actions up to the first divergence. Shorten that prefix during diagnosis.

```sh
npm install --no-save --package-lock=false playwright@1.65.0
npx playwright install webkit
node checks/packing.mjs 617
```

## A task to try

After fixing a document export, reopen the result in its intended consumer and inspect both the changed field and a neighboring field.

Open [ship-workflow](skills/ship-workflow/SKILL.md).
