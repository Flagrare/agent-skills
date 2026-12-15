# Any interface: the surface and its driver

The steps in `/flagrare:ux-audit`, `/flagrare:design-review`, `/flagrare:interaction-polish` and `/flagrare:ui-review` are written with a web app as the worked example. The method is the same for every interface a person looks at and operates. Only two things change: the **surface** (what kind of interface it is) and the **driver** (how you operate it and capture what it shows).

Pick both before the first step, say them in one line ("Surface: an editor add-on's card. Driver: the project's own UI test harness, in a real window."), and keep them for the whole run.

## Pick the driver

Use the first one on this list that exists for the target. Do not skip down the list because a lower one is less work.

1. **The surface's own automation.** For a web app this is Chrome DevTools MCP, as the skill describes. For anything else, look for what the project already uses to operate its interface in tests: an end-to-end or UI test harness, a scripted "stand-in user", a simulator or emulator with its command line (`xcrun simctl`, `adb`), an accessibility or UI-automation API, a debug command that opens a named screen, a pseudo-terminal for a text interface. A harness that can put the interface into a state and save a picture of it is a driver.
2. **A computer-use or screen tool the user has allowed**, when one is available and the target is a window on their machine.
3. **A capture script you add to the project's harness.** If the harness can reach the state but cannot save a picture, add the smallest hook that does, and say you did.
4. **The user's own captures.** Ask for a screenshot or a short recording of each state on your list. This is a static review: say so at the top of the report, list every state you asked for and did not get, and never report it as a walk.

If none of these works, stop and tell the user what is missing. Your own opinion of one screenshot is not a substitute for the chain, and it is never reported as one.

Whatever the driver, the user should be able to see it work at least once: a real window, not only a headless run, for anything where layout, fonts or scale can differ between the two.

## What each web term means elsewhere

| In the skills (web) | Any interface |
|---|---|
| Route, page, URL | A **screen**: any place the user can be. A window, a dialog, a panel, a card, a menu, a mobile screen, a command's output. |
| Enumerate routes from the source | List the screens from the source that defines them: the scene or view files, the window and dialog classes, the navigation graph, the command table. When there is no such source, list them from the entry point by opening everything reachable. |
| Navigate to a URL | Put the interface in that screen with the driver: open the window, run the command, replay the steps that lead there. |
| Dev server running | The app, editor, simulator or terminal session is running in the state the screen needs. |
| Accessibility tree snapshot | The list of everything the user can operate on the screen: the UI tree from the automation API, the harness's own listing of controls, or, for captures only, what you can see. |
| Viewport (mobile-first) | The size and scale the user really has: the window size, the device, the display scale (a high-density display often differs from a headless run), the terminal's columns. |
| Click, fill | The surface's own input: pointer, touch, keyboard, controller, typed command. |
| Hover, focus, pressed | The same states where the surface has them. A touch screen has no hover; a text interface has focus and selection only. Skip what does not exist and say so in coverage. |
| Loading under a throttled network | Any wait the user sits through: a slow call, a long computation, a file being read. Make it slow with the harness (a delayed stub) so the waiting state can be captured. |
| `prefers-reduced-motion` | The platform's reduce-motion setting, or the app's own, whichever the interface reads. |
| Design tokens, CSS variables | Wherever the interface keeps its look: theme resources, style constants, a palette file, the component library. |
| Computed styles | The values the running interface really uses: read them from the theme source, or measure them on the capture. |
| `transform` and `opacity` only | Animate what the platform can draw without laying the screen out again. On most toolkits that is position offset, scale, rotation and transparency, not size or anything that moves its neighbours. |
| Gate hover behind `(hover: hover)` | Give hover feedback only where a pointer exists, and never put information behind hover alone. |
| Playwright `recordVideo` | The surface's own recorder: the engine's movie writer, the simulator's screen recording, a screen capture of the window, a terminal recording. Real time, the pointer or focus visible. |

## Things that only exist off the web

Check these as well when the surface has them:

- **Display scale and font size.** A layout that fits at one scale can overlap at another. Capture at the scale the user runs.
- **The host's own chrome.** An add-on, extension or embedded panel lives inside someone else's interface. Does it cover the host's content, follow the host's theme, and stay inside the host's window?
- **Window size limits.** What happens when the window is as small as the platform allows?
- **Keyboard-only use.** Many desktop and editor users never touch the pointer.
- **Text interfaces.** Width at 80 columns, colour that carries meaning alone, output that scrolls the prompt away.

## What does not change

Coverage discipline, the severity ladder, the finding triggers, the design lenses, the frequency gate, one session and one set of captures for all lenses, the report written before any fix, and the re-capture after each fix.
