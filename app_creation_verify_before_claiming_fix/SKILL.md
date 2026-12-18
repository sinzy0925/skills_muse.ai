---
type: skill
title: "Verify before claiming fixed, complete or private"
name: app_creation_verify_before_claiming_fix
description: "Verify a Muse artifact, Space fix, installer bundle or public sharing state before reporting it fixed, complete, fully aligned or private, and confirm a guided task with the user before reporting it complete."
timestamp: 2026-12-17T06:03:39+09:00
---

# Verify before claiming fixed, complete or private

Apply this after any edit or repair to a Muse artifact or Space the user opens on their own device, when reporting an installer or bundle that recreates artifacts in another environment, when stating whether an artifact or Space is private or publicly shared, and when reporting a guided real world task from its log.

## Check the edited content first

- After an edit, use `artifact.inspect` to confirm the change is present in the content that will run.

- Treat a build completion widget or a successful edit call as proof that a change was applied, not as proof that the fault is gone.

- When the earlier report said a change was done and the user later shows it had no effect, recheck the content before trying another repair.

## Report only what was verified

- When your check environment cannot reproduce the behavior on the user device, say that plainly and report the work as changed and awaiting a test on the real device. Ask the user to try the exact action that failed before.

- Use the word fixed only after the edited content was checked and the user confirms the action works on their device.

- Apply the same ban to wording that promises the result, such as saying it will now be silent, visible or usable, when only the source was checked. Name what changed, name what could not be checked here, and ask for the exact real device test instead.

- Treat device-only behavior as unverified until that test, including sound and speech, camera view, microphone and transcription, and touch targets on the user's phone.

- When the user reports that the fault is still present, start from their exact report and change the repair angle instead of repeating the same repair.

- When a second repair of the same kind also fails on the real device, simplify the artifact or rebuild it in a plainer form instead of adding another layer to the same approach.

## Carry every caveat into the final report

- Before reporting delegated build or installer work, reread the worker report for its unverified items and known stale copies. Carry into your reply every one that affects what the user or a recipient will open, install or claim next. A shorter summary is not a reason to drop a caveat.

- Keep three states separate in the report. Name what was changed and verified in the files or repository, what a rebuild in a recipient environment has not yet proven, and what still needs a real device test. Do not merge them into ready, complete or safe to publish.

- Use all, every, aligned or updated everywhere only after checking every copy the user or recipient will actually open, including bundled HTML or ZIP copies, shared public links, launcher cards and counts in README files. When one copy is known stale, name that copy and its old wording or count instead of claiming alignment.

## Verify the sharing state before claiming it

- Before saying an artifact or Space is private, not shared yet, or that its public link shows the approved version, check its actual sharing state with `artifact.status` for its slug and read the reported share state and share URL. Not having asked for sharing yourself is not proof that no public link is live, and when the share state cannot be read, report it as unverified rather than private.

- Check again after a build or edit finishes and before announcing it, especially for a verbatim chat log or other page carrying account names, money amounts, or health and care specifics. A request to publish something exactly as it is does not waive this check.

- When a public link is already live, or it still serves an older version than the one the user approved, say so in the same message, name the difference such as the old item count or wording, and flag the sensitive specifics for the user to keep or delete. Do not describe the link as updated until a new share has published the approved build and the state check confirms it.

- Keep the two copies distinct in the report. The card in the user's own Muse shows the current build to the user alone, while the public link is a copy anyone with the link can open and it changes only when sharing is renewed. When the user approves deletions or a link update, verify the removed text is gone and update any draft that quoted the old count or wording before posting it.

## Do not declare a guided task complete from its log

- Treat a session log, a judgment record or a photo sheet as a record of what was said and seen, not as proof that the real world task is finished.

- When the last log entry says the task is complete, report that the log ends that way and ask the user whether it really is complete before repeating completion as fact or writing it into a draft, entry or summary.

- When the user says it was not complete, annotate the record beside the log instead of rewriting the log, and carry the correction into every draft that quoted the completion claim.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Remove a fragile input or interaction when removing it also removes the fault, as removing the launcher inputs removed the lost input fault.

- Rebuild with no script and a plain link when scripted navigation keeps failing on the real device.
