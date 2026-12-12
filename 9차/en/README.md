<!-- ky-reader:start -->
<p align="center"><a href="../../en/README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=ETF-Project&amp;view=doc&amp;file=9%EC%B0%A8%2Fen%2FREADME.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="../../en/docs/levels/level1.md"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../en/docs/levels/level2.md"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../en/docs/levels/level3.md"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../en/docs/levels/level4.md"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../en/docs/levels/level5.md"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

<h1 align="center">ETF Project · Revision 9</h1>

<p align="center"><a href="../README.md">한국어</a> · <b>English</b></p>

**A current dashboard and guarded controls for the existing paper-trading engine.**

| Component | Responsibility | Boundary |
| :--- | :--- | :--- |
| **Revision 9** | Port 8879 dashboard, status and controls | Opening the screen does not start research |
| **Revision 6** | Collection, training and paper operation | Existing worker and completed weights retained |
| **Revision 8** | Separate forward comparison | Fixed rules, same starting cash and holdings |
| **Final launcher** | Opens the current dashboard | User STOP remains in force |

[LEVEL 1 - Beginner](docs/reading-levels.md#level-1) · [LEVEL 2 - Explorer](docs/reading-levels.md#level-2) · [LEVEL 3 - Practitioner](docs/reading-levels.md#level-3) · [LEVEL 4 - Advanced](docs/reading-levels.md#level-4) · [LEVEL 5 - Expert](docs/reading-levels.md#level-5)

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## What changed

| Area | Behavior | Limit |
| :---: | :--- | :--- |
| **Layout** | Shared revision 12 typography, header and in-content navigation | Actual browser light/dark/mobile rendering remains unverified |
| **Progress** | Observed training steps, free capacity and four stage states | No invented overall progress or missing denominators |
| **Time** | Remaining-time range after enough observed progress | Disabled for waiting, stop, pause, errors and stale data |
| **Charts** | Real point cards, keyboard/touch access and scrollable tables | Historical policy index is not original-account realized profit |
| **Controls** | Identity-bound pause, same-run resume and cooperative stop | Pause does not guarantee collection I/O completion |
| **Recovery** | Isolated strict library checks and completed-weight reuse | Chronos mid-optimizer adapter is not applied; fit/restore counts uninstrumented |

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## Start and inspect

1. Open the dashboard launcher in the final folder and visit `http://127.0.0.1:8879/`.
2. Read connection status, data time and training state before using any controls.
3. Use pause only at a supported training-wait boundary. Read stop and new-start confirmations.
4. Treat a new run from completed weights separately from resuming the same suspended process.

**No live brokerage orders are connected.** Isolated checks preserve research state; they do not establish better returns or rendered-browser correctness.

[Detailed five-level guide](docs/reading-levels.md) · [All revisions](docs/revisions.md) · [Full source comparison](../docs/9차%20전체%20비교.md) · [Project](../../en/README.md)
