# the-caffeinated-coder.github.io

The home page for [The Caffeinated Coder](https://github.com/the-caffeinated-coder): open-source games you play in the browser, and a phone built from the firmware up.

**Live:** https://the-caffeinated-coder.github.io/

It links the projects, each of which publishes its own page under this address:

| Project | Page | Source |
|---|---|---|
| Caffeine Commando, a retro first-person shooter | [/caffeine-commando/](https://the-caffeinated-coder.github.io/caffeine-commando/) | [caffeine-commando](https://github.com/the-caffeinated-coder/caffeine-commando) |
| Caffeine Scramble, a coffee-catching arcade game | [/caffeine-scramble/](https://the-caffeinated-coder.github.io/caffeine-scramble/) | [caffeine-scramble](https://github.com/the-caffeinated-coder/caffeine-scramble) |
| Freedoom, Phase 1 and 2 in the browser (Chocolate Doom in WebAssembly) | [/freedoom-web/](https://the-caffeinated-coder.github.io/freedoom-web/) | [freedoom-web](https://github.com/the-caffeinated-coder/freedoom-web) |
| aosp-phone, Android telephony on Cuttlefish | [FINDINGS.md](https://github.com/the-caffeinated-coder/aosp-phone/blob/main/FINDINGS.md) | [aosp-phone](https://github.com/the-caffeinated-coder/aosp-phone) |

Plain HTML and CSS, no build step, no scripts, and nothing loaded from other sites. GitHub Pages serves it straight from `main`. To preview locally: `python3 -m http.server 8000`, then open http://localhost:8000.

`tests/check.py` checks the page at desktop, tablet and phone widths (no sideways scroll, images and font load, no requests to other sites, clean console). It needs Python Playwright and Chrome: `python3 tests/check.py`.

## Licences

- The page: MIT (see `LICENSE`).
- Press Start 2P font: SIL Open Font License 1.1 (`fonts/OFL-PressStart2P.txt`).
- Screenshots and icons are from the games' own repositories.
