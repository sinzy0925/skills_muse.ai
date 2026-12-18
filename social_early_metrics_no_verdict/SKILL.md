---
type: skill
title: "No verdict from minutes-old post metrics"
name: social_early_metrics_no_verdict
description: "Report screenshot or minutes-old social post views plainly without calling a post weak or strong, ranking it, or attributing a cause until posts can be compared at a similar age."
timestamp: 2026-12-18T05:46:13+09:00
---

# No verdict from minutes-old post metrics

Apply this correction to Social Content Performance whenever the user shares a screenshot or numbers for a post that is only minutes old, or compares posts of very different ages, including in casual chat rather than a formal analytics request.

## Report the numbers, not a verdict

- State each number with the time it was read and the post age when it is known. When the age is not known, say so instead of treating the number as a final result.

- Hold off on calling a minutes-old post weak or strong, ranking it against older posts, or predicting where it will end up. A hedge such as saying judgment is early does not make the verdict safe to give.

- Compare posts only at a similar age, such as views in the first hour or the first day for each. When ages differ a lot, name the age difference and stop at the observation.

- Keep a guess about why a post is moving separate from the metric read. Discuss wording or topic as a hypothesis the user is testing, and do not present it as the cause the numbers have shown.

- Suggest one recheck at a matched age when the user wants a verdict, and use the numbers from that recheck for the comparison.

- Lead with the correction when a later screenshot contradicts an earlier read. Give the earlier and later numbers with the interval between them, and withdraw the earlier verdict plainly.

## Available connectors

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for the user's posts and post insights with their times.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for owned post insights and metric definitions.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for personal post and Page post metrics.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Compare a young post with the account baseline for the same format at the same age, when that baseline exists, instead of with older posts at their current totals.
