# Choosing a host and learning from the outcome

Use this for an engineering task where host choice could change the result, cost or time. “Learn” in a Ship Workflow request explicitly asks for this comparison. With no task supplied, ask which past task or kind of work the user wants to examine. A request to review history reads existing observations only.

## Before the work

1. Name the task kind (`explore`, `refactor`, `ui`, `fix`, `build`, or `review`), depth and acceptance check. An explicit host choice takes priority. Check which environment has the required tools, data access, permissions and verification surface. Do not start a second host just to check availability.
2. Run the helper from the target project's working directory. Resolve its path from this installed skill. Both hosts use the same history when opened in the same checkout. Each linked worktree has its own history. A history lookup never creates a database.

   ```sh
   python3 "$skill_dir/scripts/learn.py" history fix standard
   ```

3. When evidence is sparse, start in the available host. For uncertain architecture, coupled refactors and exploratory UI or debugging, consider Claude for exploration. For a clear implementation, a bounded fix or a diff review, consider Codex. Both hosts can do every phase. For UI work, favor access to the actual renderer. For separate tasks, parallelize only when authorized and ownership is independent.
4. Read the counts by host, model and effort. Compare like work with the same acceptance bar. Check verified outcomes and failures first, then rework, elapsed time and measured usage. A blocked input or expired login says something about availability. It does not show lower coding quality. Keep an untested alternative marked untested. Give repeated comparable outcomes more weight than the starting preference. If samples differ materially, disagree or come from only one host, state the uncertainty. Do not run paired paid trials by default.
5. Keep useful work moving in the current host. If another host offers a material advantage, explain why in one line. For an authorized handoff, pass the target, relevant source locations, constraints, acceptance check and next action. Use that host’s applicable project instructions. Never infer authorization to send project content, start a paid run, launch workers or publish from a host recommendation.

## After the work

For an implementation or authorized experiment where routing was relevant, append one local observation per attempted host and item, after checking the result. For read-only work, previews or a request to skip learning, leave storage unchanged unless recording was explicitly requested. Use a stable opaque run/item/host ID across retries of the record command. A new task attempt gets a new ID. Put only actual model and effort identifiers in the optional labels.

```sh
python3 "$skill_dir/scripts/learn.py" record fix standard \
  --item "$run_item_id" --host codex --outcome verified
```

Choose `verified` only after observing the acceptance check. Use `failed` for an attempted result that fails it, `blocked` for a missing prerequisite and `unavailable` for a host that could not start. Add `--rework`, `--seconds`, `--tokens` or `--usd` only when measured for that attempt. Never estimate subscription cost from token counts or substitute benchmark prices. History shows how many verified runs have each measurement. Counts with missing measurements remain visible.

Keep the human-readable observation with the existing task receipt. Mention the host lesson only if it changes a decision or the user asked to learn. A single run can suggest a future check. It cannot establish a lasting host preference. Do not rewrite global instructions, read transcripts or store prompts, source code, paths, credentials or user feedback in the database.

The helper uses Python 3 and SQLite. Data stays in the checkout’s `.ship-workflow-local/observations.sqlite3`. The helper creates a self-ignoring directory before its first write and refuses to write history over tracked files. Removing that local directory clears the history. The history view uses the last 90 days. If storage is unavailable or the project has no Git directory, continue the task with the evidence in the current session. No global memory, external telemetry or account connection is required.
