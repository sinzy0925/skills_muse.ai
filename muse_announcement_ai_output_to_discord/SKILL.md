---
type: skill
title: "AIアウトプット雑談会 告知メーカー"
name: muse_announcement_ai_output_to_discord
description: "Build the weekly announcement for the AIアウトプット雑談会 from the fixed example text, dated to the Saturday of the creation week, and post it to the AIアウトプット雑談会 thread (🧑‍💻サークル) in SHIFT AI's Discord via the built-in browser after the user's OK. The Zoom participation block (URL, meeting ID, passcode) is reproduced exactly and never changed."
timestamp: 2026-11-30T21:55:55+09:00
---

# AIアウトプット雑談会 告知メーカー

## What this skill does

Build the weekly announcement post for the AIアウトプット雑談会 (held every Saturday at 8:00), date it to the Saturday of the week it is created, and — after the user approves the text — post the same announcement text to two places in SHIFT AI オンラインコミュニティ: the Discord thread 『AIアウトプット雑談会』 and 『宣伝フリースペース』 (added by the user on 2026-11-19; from then on, always both places). The announcement's wording is written fresh each time, using the example text in [references/example-announcement.md](references/example-announcement.md) as the reference for structure, tone and content. The only fixed part is the Zoom participation block (see below): its form never changes, and its URL and passcode — which are NOT stored in this skill — are copied in exactly from the operator's own records.

Typical instruction from the user:

> muse_announcement_ai_output_to_discord を使って、今週の告知を投稿して

## Usage sheet (show it when asked)

- This skill ships with `使い方シート.md`, a plain-language explanation of how to use it, written for the operator and for anyone they hand the skill to.
- Whenever anyone asks how to use or explain this skill （使い方を教えて, 説明して, how does this work, and similar), start with the one-line summary from the top of the usage sheet (what the skill does, in one sentence), then ask which of the two they want. Never ask A or B before that summary: the listener cannot choose before knowing what the skill is. Downloading and extracting this repository's ZIP and registering the skill are prerequisites shared by every skill in the collection, so do not explain them here. Many people only want to hear the explanation and will never run the skill, so never push a setup or a run on someone who only asked a question:
- **A — explanation only:** Show the usage sheet as-is (paste its full contents or attach the file). Do not improvise a different explanation and do not shorten the sheet; the sheet is the single source for the explanation. Do not draft or post anything.
- **B — actually use it:** Compute this week's Saturday, draft the announcement (wording written fresh each time; only the Zoom block is fixed), and explain using the sheet while the draft is prepared and confirmed.

## Posting target

Post the same announcement text to both places:

- Server: SHIFT AI オンラインコミュニティ
- Forum channel: 🧑‍💻サークル
- Thread: 『AIアウトプット雑談会』
- Thread URL: not written in this skill. Look it up in Muse's own memory (kept locally, outside this skill) or ask the user.
- Second destination: 『宣伝フリースペース』 in the same server (added 2026-11-19 at the user's instruction; its URL is likewise not written in this skill — find it in Discord at posting time, or look it up in Muse's own memory).
- Posting is done via Muse's built-in browser, with the user already signed in to Discord as themselves (display name タロ.AI). The login is done by the human in advance; never ask for the password or any code in chat. No webhook or bot: the user is not a server admin, so posting as themselves in the browser is the route.

## Fixed content — the participation block

Every announcement carries the participation block in the form below. The **Zoom URL and the passcode are not stored in this skill** (removed on 2026-11-30 at the user's instruction, because this skill is published on GitHub). At draft time, copy them **exactly** — character for character, never retyped in a way that could alter a digit — from the operator's own records outside this skill (for the author, Muse's memory). The meeting ID below stays in the skill.

```
参加はこちらから😄
【Zoom URL — not stored in this skill; copy from the operator's own records】 　
ID: 849 3335 2139 　
パスコード: （not stored in this skill; copy from the operator's own records）
```

This block is the **only** fixed part of the announcement. Everything else — the opening, the seasonal greeting and the 【AIアウトプット雑談会とは？】 introduction — is rewritten each time (see Step 2).

## Step 1: Determine the date [重要]

The session is every Saturday at 8:00. The announcement is dated to **the Saturday of the week in which it is created**:

- Created Monday–Saturday → the Saturday of that same week (that day itself, when created on a Saturday).
- Created on Sunday → the following Saturday.
- Keep it simple: the target is always the Saturday of the creation week. Even if an announcement for that date has already been posted, draft and post in exactly the same way — the user sometimes posts for testing. Never move to the following week, and never stop, just because that date is already posted.

Write the date into the announcement in the form 「M月D日（土）」 (for example 11月14日（土）), and use the same month number in the seasonal opening line (「M月に入り、…」). State the computed date to the user together with the draft, so a wrong week is caught before posting.

## Step 2: Draft the announcement

Write the announcement **fresh each time**, using [references/example-announcement.md](references/example-announcement.md) as the reference for structure, tone and content — not as text to copy. The only fixed part is the participation block above, with the URL and passcode copied in exactly from the operator's own records.

The draft must include:

1. The event name 「AIアウトプット雑談会」 and an opening hook in the example's cheerful style.
2. The date from Step 1, in the form 「M月D日（土）朝8時から開催です」.
3. A **short** seasonal greeting, newly written by you each time to fit the month and season: about 3 lines, in the example's shape (a seasonal line, a line about AI moving fast, and an invitation to chat over coffee). Keep it brief.
4. The participation block, in its fixed form, with the Zoom URL and passcode copied in exactly from the operator's own records (they are not stored in this skill).
5. A short introduction of what the gathering is, headed 「💖改めてご紹介」, covering the example's points in fresh wording: every Saturday at 8:00; then 「AIを学んでいて、こんなモヤモヤはありませんか？」 followed by these five worries, each as one short quoted line — 「続けたいのにモチベーションが保てない」「AIツールが多すぎて、どれを使えばいいか迷う」「アウトプットしたいけど、何から始めたらいいか分からない」「勉強ばかりしても、すぐに忘れるから、アウトプットして記憶にとどめたい」「最新のツールに興味がある。具体的に聞いてみたい事がある」; then small breakout rooms where you can talk lightly and find hints and new perspectives; any form of output is OK （インスタ、X、YouTube、文章、画像、仕事の工夫）; a welcoming close.

Keep the whole text friendly, in the example's spirit (light emoji use is fine), and about the same length as the example — it must stay well under Discord's 2,000-character limit so it posts as one message. Do not invent facts or claims that are not in the example: no invented session topics, guests, or campaigns.

## Step 3: Confirm, then post

- Show the finished announcement and the date it carries to the user, and wait for their OK or corrections. Never post a draft the user has not seen.
- Posting an announcement for a date that is already posted is fine (test posts happen). Do not stop, warn, or check for duplicates just because the same date's announcement already exists in the thread.
- The announcement is well under Discord's 2,000-character message limit: post it as a single message, keeping the paragraph breaks. If a future variant ever exceeds the limit, split it into consecutive messages without cutting sentences, and say which you did.
- If Discord is not signed in in the built-in browser, ask the user to sign in themselves and continue after they hand control back.

## Step 4: Verify and report

- After posting, confirm the announcement is visible at the end of the 『AIアウトプット雑談会』 thread and in 『宣伝フリースペース』.
- Report: the destinations (both), the date used, and the posting time.
