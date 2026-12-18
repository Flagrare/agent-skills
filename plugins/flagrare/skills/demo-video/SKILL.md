---
name: demo-video
description: "Record and export a short demo video (20 to 90 seconds) that showcases a spike, a feature, a fix or a before/after, ready to share in a PR, a chat thread or a doc. Pins the story first (who watches, the one thing they should see, 3 to 6 beats), picks the driver by surface (a short Playwright script with recordVideo, a visible cursor and real-time pacing for the web; the platform's own recorder for desktop, mobile, games, editors and terminals), prepares a stage with test data only and nothing secret on screen, exports an H.264 MP4 under about 10 MB with ffmpeg (optional trim, captions, labelled side-by-side before/after), then watches it frame by frame before handing over the path, duration, size and a caption to paste. Never a GIF stitched from screenshots. Use when the user says 'demo video', 'record a demo', 'showcase video', 'export a video of the feature', 'video of the spike', 'screen recording for the PR', 'before/after video', or wants to show someone how a change looks and feels in motion."
---

# Demo Video

A short real-time video that shows one thing working, made to be watched by someone who did not see the work. It plays inline where people already are (a PR description, a chat thread, a doc), they can pause it and scrub it, and it is small enough to load at once.

> **No em-dashes.** Nothing this skill writes may contain an em-dash; use a comma, colon, or parentheses instead. Enforced by a repo hook. See `/flagrare:write-docs`.

The recording and export commands live in `references/recording.md`. This file says what to record, how to stage it, and when the video is done.

---

## When to Use

- A feature, fix or spike is working and the user wants to show it: "record a demo", "demo video", "showcase video", "video for the PR"
- A change is about motion or timing (a transition, a loading state, a press) and a screenshot cannot show it
- A before/after, where the viewer should see the difference in one file
- `/flagrare:ui-review` needs its before and after clips (see below)

Not for a still layout change: a screenshot, or a before/after image, says it faster.

---

## Called by `/flagrare:ui-review`

When the arguments start with `called by /flagrare:ui-review`, the caller owns the story, the stage and the hand-off. The arguments say `before` or `after`, the interaction to replay, and `out: .ui-review/`. Follow `references/recording.md` with these changes:

- **Skip Step 1 and Step 7.** The interaction and its path come from the arguments, and ui-review's Step 9 hands the video over.
- **Write to `.ui-review/`**: the script at `.ui-review/record.mjs`, the clips under `.ui-review/video/`, the side-by-side at `.ui-review/before-after.mp4`.
- **No speed-up and no cuts.** Timing is exactly what an interaction fix changes. Keep every frame at real speed; only the export to MP4 and the side-by-side are allowed.
- **Same script for both sides.** `before` writes the script and records; `after` reuses it unchanged, then combines both into the side-by-side.
- **Still do Step 6, without the length target.** A clip of one interaction runs a few seconds, not 20 to 90. Watch the result once end to end before returning the path.

---

## Workflow

### Step 1: Pin the story

Write these down before any recording. A demo without them turns into a long unscripted session that nobody watches to the end.

- **Who watches**: a reviewer, a product manager, a designer, another team. It decides how much context the first beat needs.
- **The one thing they should see**, in one sentence: "Saving a draft no longer loses the attachment."
- **3 to 6 beats**, each one short line: setup (where we are, what data), action (what the user does), result (what changes on screen). For a change, the same beats run twice: before, then after.
- **Target length: 20 to 90 seconds.** Under 20 the viewer misses the result; over 90 they stop watching.

Show the beats to the user in one short list and go on unless they change them.

### Step 2: Pick the driver by surface

| Surface | Driver |
|---|---|
| Web app | A short Playwright script with `recordVideo`, a fixed viewport, a visible cursor overlay and real input with pauses on each beat (`references/recording.md`) |
| Desktop, mobile, game, editor add-on, terminal | The platform's own recorder: the simulator's or emulator's screen recording, a capture of the one window, the engine's movie writer, a terminal recording. Pick it with `/flagrare:ux-audit`'s `references/surfaces.md` |

Whatever the driver: real time, the pointer or focus visible, one scripted path that can be replayed. A script beats driving by hand, because the before and after replay the same path and a bad take costs one re-run.

### Step 3: Prepare the stage

The video will be shared further than the people who asked for it. Everything on screen has to be safe to forward.

- **A local or test environment** with test or seeded data. Never production, and never a real customer's name, email, address, order or payment.
- **Nothing secret on screen**: no tokens, keys, session ids, passwords, internal hostnames or admin URLs, in the page, the address bar, a toast or a devtools panel.
- **A clean frame**: hide dev overlays and badges (framework error overlays, query devtools, feature-flag widgets), use a browser context without the browser's own chrome (Playwright records the page only), close notifications, and set a fixed viewport.
- **Data that tells the story**: names and numbers a viewer can read at a glance ("Test Customer", "2 items"), and the state each beat needs already set up, so nothing on camera is setup work.

### Step 4: Record

Follow `references/recording.md`: write the script, run it, and keep the raw clip. Pauses go in the script, not in editing: a few hundred milliseconds before each action and a second or so after each result, so the viewer can follow. For a before/after, record the before first, while the old behaviour still exists, with the same script and data as the after.

### Step 5: Export to MP4

Export with ffmpeg as `references/recording.md` shows: H.264, `yuv420p`, even dimensions, `+faststart`, `-crf` 20 to 23.

- **Size budget: under about 10 MB**, so chat apps and PR descriptions play it inline. Over that, trim dead time, then lower the frame rate, then scale down, then raise the crf, checking after each.
- **Optional edits**, only when they help the one thing the viewer should see: trim the start and end, a short caption per beat, speeding up a long wait (and saying so on screen, "4x, waiting for the import"), a labelled side-by-side for before/after. Never speed up the beat the demo is about.

### Step 6: Watch it

A video you did not check is not done. Extract one frame per beat (`ffmpeg -ss <time> -i <file> -frames:v 1`) and look at every one of them, then check:

- **The result beat is on screen**, settled and readable, not mid-transition or behind a spinner.
- **Nothing secret or personal** is visible in any frame: data, URLs, tokens, notifications.
- **The cursor or focus** is visible and lands on the right control.
- **Duration** is within 20 to 90 seconds and **size** is within budget (`ffprobe`).
- **Before and after** differ only by the change, and their labels are right.

Fix and re-record when any of these fails. Re-running a script is cheaper than explaining a bad video.

### Step 7: Deliver

End with one short message:

- The file path, its duration and its size
- A 1 to 2 line caption to paste next to it: what the viewer is looking at and the one thing to notice
- Where it can go (the PR description, a chat thread, a doc), as a question

Do not upload, attach or post the video anywhere without the user's OK. They decide where it goes and who sees it.

---

## Anti-patterns

- **A GIF instead of an MP4.** Field-tested the hard way: a GIF of a short demo came out at 7 MB, and an MP4 of the same frames at 1.3 MB. People also prefer the video, because they can pause it and scrub back to the moment that matters. Export MP4.
- **Screenshots stitched into a slideshow.** It drops the timing, which is often the whole point of the change. Record in real time.
- **A long unscripted session.** Five minutes of someone clicking around is a recording, not a demo. Pin the beats, script them, stay under 90 seconds.
- **Demoing on production data.** Real names, emails and orders end up forwarded to people who should never see them. Test or seeded data only.
- **Speeding up or cutting the beat that matters.** Speed-ups are for waits, said on screen, never for the interaction being shown.
- **Shipping without watching it.** The result beat hidden by a toast, a token in the address bar, a cursor that never appears: all of these are caught by looking at one frame per beat.
- **Posting it for the user.** The video goes where the user says, after they say so.

---

## Flow position

```
[implementation]
     ↓
/flagrare:smoke-test  or  /flagrare:ui-review    (the change works; ui-review calls this skill for its before/after)
     ↓
/flagrare:demo-video                             (this skill: a short MP4 that shows it)
     ↓
/flagrare:open-pr                                (the video and its caption go in the description, if the user wants)
```

A spike can come here straight from the prototype: the demo is often the spike's main output.

---

## References

- `references/recording.md`: the Playwright script (cursor overlay, per-beat captions, real input), the ffmpeg export and size budget, trim, speed-up, side-by-side, frame checks, and recorders for surfaces that are not a web page
