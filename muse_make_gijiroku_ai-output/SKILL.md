---
type: skill
title: "AIアウトプット雑談会 議事録メーカー"
name: muse_make_gijiroku_ai-output
description: "Create short meeting minutes and a super-simple report for the AIアウトプット雑談会 from a transcript, then post the minutes with the supplied image to the AIアウトプット雑談会 thread (🧑‍💻サークル) and the text-only simple report to サークル開催報告 in #サークルリーダー交流, both in SHIFT AI's Discord after the user's OK."
timestamp: 2026-11-13T20:45:51+09:00
---

# AIアウトプット雑談会 議事録メーカー

## What this skill does

Turn the transcript （議事内容の文字起こし） of an AIアウトプット雑談会 session into two deliverables and post each to its own destination, after the user approves the texts:

1. **新議事録** (short meeting minutes) **with the supplied image** → the Discord thread 『AIアウトプット雑談会』
2. **超簡単議事録** (super-simple report) **as text only** → 『サークル開催報告』 in the #サークルリーダー交流 channel

Typical instruction from the user:

> 議事内容を要約した上で、添付の画像と一緒に
> 1. SHIFT AIの🧑‍💻サークルにある『AIアウトプット雑談会』に新議事録と画像を投稿して
> 2. SHIFT AIの＃サークルリーダー交流にある『サークル開催報告』に超簡単議事録を文章のみ投稿して

## Usage sheet (show it when asked)

- This skill ships with `使い方シート.md`, a plain-language explanation of how to use it, written for the operator and for anyone they hand the skill to.
- Whenever anyone asks how to use or explain this skill （使い方を教えて, 説明して, how does this work, and similar), start with the one-line summary from the top of the usage sheet (what the skill does, in one sentence), then ask which of the two they want. Never ask A or B before that summary: the listener cannot choose before knowing what the skill is. Downloading and extracting this repository's ZIP and registering the skill are prerequisites shared by every skill in the collection, so do not explain them here. Many people only want to hear the explanation and will never run the skill, so never push a setup or a run on someone who only asked a question:
  - **A — explanation only:** Show the usage sheet as-is (paste its full contents or attach the file). Do not improvise a different explanation and do not shorten the sheet; the sheet is the single source for the explanation. Do not draft or post anything.
  - **B — actually use it:** Collect the four required inputs (today's date, next session's date, participant count, first-timer count) plus the transcript and the image, then explain using the sheet as the drafts are prepared. Without the four inputs, stop and ask for the missing ones, exactly as Step 1 requires.

## Posting targets

Both are in the server SHIFT AI オンラインコミュニティ, posted via Muse's built-in browser with the user already signed in to Discord as themselves (display name タロ.AI). The login is done by the human in advance; never ask for the password or any code in chat.

1. **Minutes + image**
   - Forum channel: 🧑‍💻サークル
   - Thread: 『AIアウトプット雑談会』
   - Thread URL: not written in this skill. Look it up in Muse's own memory (kept locally, outside this skill) or ask the user.
2. **Super-simple report, text only (no image)**
   - Channel: ＃サークルリーダー交流
   - Thread/topic: 『サークル開催報告』
   - Thread URL: not written in this skill. Look it up in Muse's own memory (kept locally, outside this skill) or ask the user. (Confirmed 2026-11-04: the only thread with this name in ＃サークルリーダー交流.)

## Step 1: Validate the input before writing anything [重要]

Check that the user's input (the transcript or the accompanying message) contains all four of these:

1. 今日の日付 (the date of this session)
2. 来週の日付 (the date of the next session)
3. 今日の参加人数 (today's participant count)
4. 新規参加人数 (the number of first-time participants)

If any one of them is missing, STOP. Do not draft anything and do not post. Tell the user exactly which item is missing and ask them to supply it.

## Step 2: Write the new minutes （新議事録）

- Base the new minutes on the transcript, using the previous minutes in [references/previous-minutes.md](references/previous-minutes.md) only as a reference for structure and tone.
- **Keep it short and simple.** The previous minutes are long; the new one must be much shorter and plainer than that example. Cut detail aggressively: topics and conclusions, not a retelling.
- End the minutes with the next meeting schedule （次回予定）.
- Never invent facts, names, numbers or topics that are not in the transcript.
- Destination: the 『AIアウトプット雑談会』 thread, posted together with the image the user supplied.

## Step 3: Write the super-simple report （超簡単議事録）

Always produce this second format as well, filled from the same material:

```
━━━━━━━━━━━━━━━━━━━━
📝サークル開催報告
■サークル名：ＡＩアウトプット雑談会
■開催日： YYYY/MM/DD
■参加者数： ？？人
■新規参加者数：？人
■内容：
■感想：
■特に報告したい目新しい内容：
■次回予定：YYYY/MM/DD
━━━━━━━━━━━━━━━━━━━━
```

- ■特に報告したい目新しい内容： do NOT force an entry. Fill it only when the session contained something genuinely novel — a topic that sounds first-of-its-kind or innovative, or something with especially wide practical use. Otherwise leave it blank or write なし.
- Destination: 『サークル開催報告』 in #サークルリーダー交流, posted as **text only — never attach the image to this one**.

## Step 4: Confirm, then post

- Show the finished minutes and the super-simple report to the user and wait for their OK or corrections before posting. Never post a draft the user has not seen.
- After the OK, post in this order:
  1. Minutes **with the supplied image attached** → 『AIアウトプット雑談会』 thread (🧑‍💻サークル)
  2. Super-simple report, **text only** → 『サークル開催報告』 (#サークルリーダー交流)
- Discord messages are limited to 2,000 characters: if a text is longer, split it into consecutive messages without cutting sentences, or attach it as a file — and say which you did.
- After posting, confirm each post is visible at the end of its destination and report the result (both destinations, times, and that the image went only to the minutes post).
