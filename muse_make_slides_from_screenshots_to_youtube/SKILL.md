---
type: skill
title: "スクショ・動画から手順スライド作成（印刷も動画も使える） (Slides from Screenshots, for Print and YouTube)"
name: muse_make_slides_from_screenshots_to_youtube
description: "Turn a set of screenshots or a procedure video (in filename/timestamp order) plus the user's one-line brief into an editable Google Slides how-to deck that works for print and for YouTube at once: original images pasted as-is, privacy masks and numbered annotations added as movable slide shapes on top, the action for each page written on the slide itself in large bold text so the deck stands alone as a manual, and a spoken-style narration of the same steps in every slide's speaker notes for YouTube use. Integrates and replaces the earlier narration-only and no-notes screenshot slide skills."
timestamp: 2026-11-20T21:52:40+09:00
---

# スクショ・動画から手順スライド作成（印刷も動画も使える） (Slides from Screenshots, for Print and YouTube)

## What this skill does

Turn the user's screenshots of a procedure (PC screens, app screens, photos of steps — including footage of hands-on / analog work) into an editable Google Slides how-to deck that works **both ways at once**:

- **On the slide itself:** the work to do on each page is written under the image in a large bold instruction band, so the deck stands on its own — it can be read on screen, printed as a work manual, or posted at a workplace.
- **In the speaker notes:** every slide also carries a narration script in spoken style, ready to be read aloud for a YouTube walkthrough.
- Original images are pasted onto slides **unedited**. Privacy masks and annotations are placed **as slide shapes on top of the images** (rectangles, ellipse outlines, numbered badges), so the user can drag and fine-tune them in Google Slides.
- Slide body text stays editable text (never flattened into images).

This skill is the integrated successor of two earlier skills, which it replaces:

- `muse_make_slides_with_narration_from_screenshots_to_youtube` (explanations mainly in the speaker notes, for YouTube)
- `muse_make_slides_without_narration_from_screenshots` (explanations on the slide only, no notes, for presentation / print)

Do not retire, delete, or rename those two skills, and do not update launchers, the installer, or GitHub for this integration, unless the user explicitly says so. Until then this skill is simply the one to call for new screenshot / video procedure decks.

First runs of the predecessors: 2026-11-08, a Google-account creation guide from 8 PC screenshots (10 slides, narration version) and a Chrome-profile guide from 7 screenshots (9 slides, no-notes version). The user explicitly rejected baking annotations into the image files; slide-shape overlays are the point of this skill.

## Usage sheet (show it when asked)

- This skill ships with `使い方シート.md`, a plain-language explanation of how to use it, written for the operator and for anyone they hand the skill to.
- Whenever anyone asks how to use or explain this skill （使い方を教えて, 説明して, how does this work, and similar), start with the one-line summary from the top of the usage sheet (what the skill does, in one sentence), then ask which of the two they want. Never ask A or B before that summary: the listener cannot choose before knowing what the skill is. Downloading and extracting this repository's ZIP and registering the skill are prerequisites shared by every skill in the collection, so do not explain them here. Many people only want to hear the explanation and will never run the skill, so never push a setup or a run on someone who only asked a question:
  - **A — explanation only:** Show the usage sheet as-is (paste its full contents or attach the file). Do not improvise a different explanation and do not shorten the sheet; the sheet is the single source for the explanation. Do not run any connection check or setup.
  - **B — actually use it:** Tell them 「接続を確認してから説明します」, then run the Google Drive and Google Slides connection checks (share a connect link and wait if a service is not connected), and explain using the sheet while collecting the screenshots or video and the one-line brief.

## The two-layer text rule (the point of the integration)

Each step is written **once** as source content — what to do, in what order, and what to watch out for — and then rendered in two forms. Never write the two forms independently, or they will drift apart.

1. **Instruction band (on the slide, for the eye):** one action line in large bold text (~22pt) in a highlighted band under the image, referencing the annotation numbers (e.g. 「作ったアカウントのメールアドレス（①）を入力して、『次へ』（②）を押す」). Add a small sub-line (~13pt) only for a caution or a note (e.g. 「※貼り直すと粘着が落ちるので、一発で貼る」). Keep it short enough to read at a glance while working.
2. **Narration (in the speaker notes, for the ear):** the same step rewritten as natural spoken text — what is being done, why, and the tips — **not** a copy of the instruction band read aloud. A deck whose notes merely repeat the slide text makes a wooden video.

If a step's instruction does not fit the band at ~22pt, **split the step into two slides** instead of shrinking the photo or the text. The photo and the large text are both the product.

## Inputs (validate first)

Ask for everything this skill needs in one batch at the start, never one question at a time later. Number the questions, show how to answer each one (choices or a one-line example), and state the default that applies when an item is left unanswered, so the user can reply in a single message. The batch covers:

1. The screenshots, with a known order. Default order: filename timestamps ascending, when filenames carry them. A video file instead of screenshots is also fine — see the video section below.
2. A one-line brief from the user, three parts. If any part is missing, ask using exactly these prompts:
   - 何の写真か（試作品？ 完成品？ いただきもの？）
   - 目的は何か（宣伝したい／記録したい／感謝を伝えたい）
   - 誰・どこなのか、強調したい点は何か
3. Whether real names / email addresses / other personal information visible in the screenshots should be masked. Default: mask them; confirm with the user when unsure what counts.
4. If any image is to be generated (for example a cover visual), the image style from the fixed list in "Image generation rules" below; the default is cool and stylish.

The main use (printed manual / YouTube video / both) does **not** need to be asked: the deck is always built for both. If the brief is missing, STOP and ask before building anything. A one-line brief dramatically improves captions and narration; do not guess the purpose.

## If the input is a video file instead of screenshots

The same workflow applies, with one added front step:

1. Accept the video (mp4). Large files come via Google Drive, because chat attachments have a size cap. This includes footage of analog, hands-on work (for example packing, cooking, assembly): the frames are photos of steps, and the same deck is built from them.
2. Extract frames with ffmpeg — at scene changes, at fixed intervals, or at timestamps the user names. Frame resolution is the video's resolution.
3. Present the candidate frames and agree the selection with the user. With screenshots the user has already curated the key scenes; with a video, this selection step replaces that curation.
4. Treat the selected frames as the screenshots. Order is by timestamp. Everything from Step 1 of the Workflow onward (structure, coordinates, overlays, instruction bands, narration) is unchanged.
5. If the video has narration audio, transcribe it (faster-whisper) and use the transcript as the draft source for **both** text layers, aligned to the steps: the spoken explanation is condensed into the instruction band's action line and cautions, and kept in spoken form — cleaned up, not verbatim — as the speaker-note narration. Still show the user the resulting texts with the deck. Note: on a first transcription run the speech model may need to be downloaded and the environment may repeatedly ask for sharing confirmation; tell the user about this extra step before starting transcription work.

## Workflow

### Step 1: Structure proposal [checkpoint]

Propose the deck structure first (title slide + one slide per step + a summary/notes slide) and wait for the user's OK before building. Note anything in the screenshots that needs a decision (visible personal info, unclear targets to mark, steps that seem out of order).

### Step 2: Locate elements and verify coordinates locally

For each screenshot:

1. Use visual grounding to locate every element that needs a mask or a mark (click targets, input fields, buttons, the place to watch in a photo of hands-on work, personal information). Work in normalized 0–1000 coordinates per image.
2. Render a **private local preview** (e.g. PIL) with the masks and marks drawn at those coordinates and **look at every preview image**. Grounding coordinates are often slightly off; masks especially must be checked and widened until the personal information is completely covered, including on screens where the same information appears again in the background (e.g. address suggestions still visible on the next screen).
3. Only after the previews are clean, carry the same coordinates into the deck build.

Never ship a mask you have not visually verified on the preview.

### Step 3: Build the deck

- 16:9. House style: background #F7FAFF, orange #E87A2E accent, blue #2E6BE6 hairline, Arial.
- Title slide: deck title, one-line subtitle, what to prepare if relevant.
- Step slides: step chip + heading (~29pt), the original screenshot fitted large, below it the **instruction band** (light-orange rounded band, large bold text ~22pt referencing the annotation numbers), a small sub-line (~13pt) only when a caution or note is needed, and **speaker notes with the narration** for that step.
- Summary slide: the key points / cautions as large bullets (~22pt).
- Speaker notes on **every** slide: a narration script in spoken style describing the work on that page (what to do, what to watch out for), so the user can read it as-is for a YouTube video. The title and summary slides get notes too.
- Overlays per screenshot, in this order: image, mask rectangles (dark fill #2D2D2D, no line), ellipse outlines (no fill, red #E21E1E, ~3.5pt), numbered badges (red filled circles, white bold numbers, sized to stay readable at a distance) placed at the ellipse's top-left, nudged outside so the marked area stays readable.
- Number marks in action order per page. If a page has several points to mark, number all of them. Visible elements the user names (e.g. a 「次へ」 that is not on the main path) get a number too when the user asks; explain such exceptions in the narration.

Build with python-pptx, upload the .pptx to Google Drive with conversion to Google Slides (mimeType application/vnd.google-apps.presentation).

### Step 4: Cover and thumbnail, last

Design the cover (title slide) finish and any generated cover or thumbnail image only after every step slide and the summary slide are built. Review the finished deck as a whole, pick its strongest visual, and match the deck's final title wording. A cover or thumbnail designed with the whole deck in view is consistently stronger than one made first. Follow the image generation rules below for any generated image.

### Step 5: Verify and report

Read the presentation back and check: slide count, one image per step slide, overlay shapes present (element counts), an instruction band present on every step slide, and speaker notes present on **all** slides. Report the Slides URL and what was masked/annotated.

## Image generation rules

- These rules apply only when an image is generated (for example a cover visual or a thumbnail). The screenshots themselves are never regenerated or edited.
- Write every image prompt in English and submit it in English. Only the text that must appear inside an image stays in the content's language, quoted inside the English prompt.
- Offer the image style as a choice from a fixed list: 1. cool and stylish (the standing default, recommended), 2. flat and clear, 3. photo-like, 4. warm hand-drawn, 5. minimal. When the user does not choose, use the cool and stylish default.

### Revisions

- The user will fine-tune shapes themselves; that is expected and is why overlays are shapes.
- When the user asks Muse to fix a slide, rebuild and re-upload **to the same file** (drive files update) so the link does not change — but tell the user plainly that a whole-deck re-upload overwrites any manual adjustments they already made, and ask them to flag if that is a problem.
- Numbering or wording corrections from the user (e.g. "ステップ2は、次へが③") are applied exactly as stated; adjust **both** the instruction band and the narration to match, so the two layers never disagree.

## Rules

- Never edit the original image files. All annotation lives on the slides.
- Never record or reveal personal information found in the screenshots; mask it in the deliverable and do not repeat it in chat.
- Do not upload or publish anything beyond the agreed deck without the user's OK.
- This skill is local only unless the user says otherwise: do not add it to the GitHub README (the README lists only the two skills the user chose on 2026-11-05).
