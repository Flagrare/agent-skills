# Recording and exporting the demo

The recipe `/flagrare:demo-video` follows, and the one `/flagrare:ui-review` uses through it. A demo has to show timing: how fast the press responds, how the dialog enters, whether the spinner flashes. Screenshots stitched into a GIF throw the timing away and read as a slideshow. So the video is a real-time recording, with a cursor the viewer can follow.

`<out>` below is the output folder: `.demo/` by default, `.ui-review/` when `/flagrare:ui-review` calls. Keep it out of git.

## What you need

- **Playwright from the project.** Resolve `@playwright/test` (or `playwright`) from the project's `node_modules`, the same way `/flagrare:visual-diff-branches` does in its `scripts/lib.mjs`: run the script with the project root as the working directory. Do not install Playwright into the skill folder.
- **ffmpeg** for the MP4 export. Check with `command -v ffmpeg` before promising an MP4. Without it, ship the `.webm` Playwright wrote and say so in the hand-off.
- **A saved login**, when the target is behind auth: a Playwright `storageState` file (most projects with Playwright e2e already write one in a setup project). Use a test account, never a real customer's.

Run the script with the sandbox disabled when the agent sandbox blocks `localhost`. If `launch()` fails with "Executable doesn't exist", the project's Playwright version has no downloaded browser: launch the installed Chrome with `chromium.launch({ channel: 'chrome' })` rather than downloading one. If `newPage()` then fails with "Video rendering requires ffmpeg binary", `recordVideo` needs Playwright's own small ffmpeg build, which a system ffmpeg does not replace: run `npx playwright install ffmpeg` from the project (about 1.5 MB, in Playwright's cache, nothing system-wide).

## The script (web)

Keep it in `<out>`, out of git. It replays one path, the same path for before and after.

```js
// <out>/record.mjs  usage: OUT=<out> node <out>/record.mjs demo|before|after
import { createRequire } from 'node:module';
import path from 'node:path';
import fs from 'node:fs';

const { chromium } = createRequire(path.join(process.cwd(), 'package.json'))('@playwright/test');
const label = process.argv[2] ?? 'demo';
const size = { width: 1280, height: 800 }; // fixed, and even on both sides
const out = path.resolve(process.env.OUT ?? '.demo', 'video', label);

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: size,
  recordVideo: { dir: out, size },
  // storageState: 'playwright/.auth/user.json',
});

// Playwright videos have no cursor. Draw one that follows the real mouse events,
// plus a caption strip the script fills per beat.
await context.addInitScript(() => {
  const draw = () => {
    const dot = document.createElement('div');
    Object.assign(dot.style, {
      position: 'fixed', left: '-40px', top: '-40px', width: '20px', height: '20px',
      margin: '-10px 0 0 -10px', borderRadius: '50%', pointerEvents: 'none',
      background: 'rgba(0,0,0,0.35)', border: '2px solid #fff',
      boxShadow: '0 0 0 1px rgba(0,0,0,0.4)', zIndex: '2147483647',
      transition: 'transform 90ms ease-out',
    });
    const cap = document.createElement('div');
    cap.id = '__demo_caption';
    Object.assign(cap.style, {
      position: 'fixed', left: '24px', bottom: '24px',
      padding: '8px 14px', borderRadius: '8px', pointerEvents: 'none',
      background: 'rgba(0,0,0,0.75)', color: '#fff', font: '600 18px system-ui, sans-serif',
      zIndex: '2147483646', display: 'none',
    });
    document.documentElement.append(dot, cap);
    addEventListener('mousemove', (e) => { dot.style.left = `${e.clientX}px`; dot.style.top = `${e.clientY}px`; }, true);
    addEventListener('mousedown', () => { dot.style.transform = 'scale(0.7)'; }, true);
    addEventListener('mouseup', () => { dot.style.transform = ''; }, true);
  };
  if (document.documentElement) draw(); else addEventListener('DOMContentLoaded', draw);
});

const page = await context.newPage();

// Move like a person: a glide to the target, a short pause, then a real press.
async function press(locator) {
  const box = await locator.boundingBox();
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2, { steps: 30 });
  await page.waitForTimeout(300);
  await page.mouse.down();
  await page.waitForTimeout(80);
  await page.mouse.up();
}

// One short line per beat; an empty string hides it. 'top' for Before/After labels,
// or whenever the bottom corner would cover the control the beat is about.
async function caption(text, where = 'bottom') {
  await page.evaluate(([t, w]) => {
    const el = document.getElementById('__demo_caption');
    if (!el) return;
    el.textContent = t;
    el.style.display = t ? 'block' : 'none';
    el.style.top = w === 'top' ? '24px' : '';
    el.style.bottom = w === 'top' ? '' : '24px';
  }, [text, where]);
}

await page.goto('http://localhost:3000/checkout');
await page.waitForLoadState('networkidle');
await caption('1. Cart with two test items');
await page.waitForTimeout(1200);

await caption('2. Pay');
await press(page.getByRole('button', { name: 'Pay now' }));
await page.waitForTimeout(1500); // let the result settle on camera

const video = page.video();
await context.close(); // the video file is written on close
await browser.close();
fs.renameSync(await video.path(), path.join(out, `${label}.webm`));
console.log(path.join(out, `${label}.webm`));
```

Rules for the replay:

- **Real input only.** `page.mouse.move` with `steps`, `mouse.down` and `mouse.up`, `keyboard.type` with a `delay`. `locator.click()` teleports the pointer and the cursor jumps.
- **Pauses are for the viewer**, a few hundred milliseconds before each press and a second or so after each result.
- **Same script, same data, both sides.** The before and after must differ only by the change. Reset any state the path creates (a draft, an added item) before the second run.
- **Show the reduced-motion version too** when a motion change ships: `await page.emulateMedia({ reducedMotion: 'reduce' })` before `goto`, recorded as its own clip.
- **Captions are optional.** Leave `caption()` out when the screen already says what happens. Keep the strip off the control the beat is about (sticky footers and toasts live in the bottom corners too). The page overlay works everywhere, while ffmpeg's `drawtext` filter is missing from many builds.

## Export to MP4

```bash
# One clip to MP4: H.264, yuv420p, even dimensions, streams before it fully loads
ffmpeg -y -i <out>/video/demo/demo.webm \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" \
  -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart -an \
  <out>/demo.mp4
```

- **`yuv420p`** is what browsers, phones and chat apps decode. Other pixel formats play in some places and show black or fail in others.
- **Even width and height** are required by `yuv420p`; the `scale` expression rounds down to the nearest even number.
- **`+faststart`** moves the index to the front, so the video starts playing before it has fully downloaded.
- **`-crf 22`** (range 20 to 23) keeps text sharp at a small size. Lower is bigger and sharper.
- **`-an`** drops audio; a browser recording has none worth keeping.

**Size budget: under about 10 MB**, so chat apps and PR descriptions play it inline instead of as a download. If it is over, shrink in this order and re-check:

1. Trim dead time (below).
2. Lower the frame rate: add `fps=15` before `scale` in `-vf`. UI demos rarely need more.
3. Scale down: `scale=960:-2` in place of the even-size expression (`-2` keeps the aspect ratio and an even height).
4. Raise `-crf` by 2 to 4. Stop when small text starts to smear.

Check with `ffprobe -v error -show_entries format=duration,size -of default=nw=1 <file>`.

## Optional edits

**Trim** the start and end (page loading, the script's last pause): put `-ss <start> -to <end>` before `-i`, in seconds.

```bash
ffmpeg -y -ss 1.0 -to 14.5 -i <out>/video/demo/demo.webm \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" -c:v libx264 -crf 22 -pix_fmt yuv420p -movflags +faststart -an \
  <out>/demo.mp4
```

**Speed up a wait** (a long upload, a slow job) and say so on screen, with a caption such as "4x, waiting for the import" set before the wait. Never speed up the beat the demo is about. This splits the clip at 2 s and 4 s and plays the middle at 4x:

```bash
ffmpeg -y -i <out>/video/demo/demo.webm -filter_complex \
  "[0:v]trim=0:2,setpts=PTS-STARTPTS[a]; \
   [0:v]trim=2:4,setpts=(PTS-STARTPTS)/4[b]; \
   [0:v]trim=4,setpts=PTS-STARTPTS[c]; \
   [a][b][c]concat=n=3:v=1:a=0,scale=trunc(iw/2)*2:trunc(ih/2)*2[v]" \
  -map "[v]" -c:v libx264 -crf 22 -pix_fmt yuv420p -movflags +faststart <out>/demo.mp4
```

**Before and after side by side** in one file, at full size (both clips come from the same fixed viewport):

```bash
ffmpeg -y -i <out>/video/before/before.webm -i <out>/video/after/after.webm -filter_complex \
  "[0:v][1:v]hstack=inputs=2,scale=trunc(iw/2)*2:trunc(ih/2)*2[v]" \
  -map "[v]" -c:v libx264 -crf 22 -pix_fmt yuv420p -movflags +faststart <out>/before-after.mp4
```

`hstack` needs both inputs at the same height. Only when they differ (two devices, two window sizes), scale each to one height first: `[0:v]scale=-2:800[l];[1:v]scale=-2:800[r];[l][r]hstack=inputs=2`. A wide result over the size budget shrinks the same way as one clip.

`hstack` runs to the end of the longer clip and freezes the shorter one on its last frame. Record both with the same trailing pause so neither half sits frozen while the other moves. Label the halves with the script's `caption('Before', 'top')` and `caption('After', 'top')` in each run. With an ffmpeg that has `drawtext`, `drawtext=text='Before':x=20:y=20:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.5` on each input before `hstack` does the same. With neither, put the labels in the caption you hand over.

**A title card**: record it as the script's first beat, a caption over the starting screen held for a second or two (`await caption('New: drafts keep their attachments'); await page.waitForTimeout(2000);`). Off the web, or after recording, use `drawtext` on the first seconds where ffmpeg has it.

## Check the frames

Pull one frame per beat and look at each one:

```bash
mkdir -p <out>/frames
ffmpeg -y -ss 2.5 -i <out>/demo.mp4 -frames:v 1 <out>/frames/beat-1.png
```

Pick the times from the script's pauses (the middle of each pause shows the settled state). Look for the cursor, the press landing on the right control, and no loading spinner where the real interaction would not show one (a slow local server can add a wait the user never sees). Then confirm duration and size with `ffprobe` as above.

## Not a web page

Playwright only records browsers. For any other interface, keep the same rules (real time, the pointer or focus visible, one scripted path replayed for before and after, MP4 out) and record with what the surface has. `/flagrare:ux-audit`'s `references/surfaces.md` says how to pick the driver for each surface.

- **A game engine or its editor:** the engine's movie writer, driven by the project's test harness.
- **A mobile app:** the simulator's or emulator's screen recording (`xcrun simctl io booted recordVideo demo.mp4`, `adb shell screenrecord /sdcard/demo.mp4`).
- **A desktop window:** a screen capture limited to that window, with ffmpeg or the system recorder.
- **A text interface:** a terminal recording, converted to MP4.

Export, shrink, combine and check the frames with the same ffmpeg commands as above.
