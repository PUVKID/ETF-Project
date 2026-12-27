<!-- ky-reader:start -->
<p><a href="../../../en/README.md">Overview</a> &nbsp;·&nbsp; <a href="../../docs/9%EC%B0%A8%20%EC%83%81%EC%84%B8.md">한국어</a> &nbsp;·&nbsp; <a href="../../../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=ETF-Project&amp;view=doc&amp;file=9%EC%B0%A8%2Fen%2Fdocs%2Freading-levels.md">Open explorer ↗</a></p>
<p><a href="../../../en/docs/levels/level1.md">Level 1 · Beginner</a> &nbsp;·&nbsp; <a href="../../../en/docs/levels/level2.md">Level 2 · Explorer</a> &nbsp;·&nbsp; <a href="../../../en/docs/levels/level3.md">Level 3 · Practitioner</a> &nbsp;·&nbsp; <a href="../../../en/docs/levels/level4.md">Level 4 · Advanced</a> &nbsp;·&nbsp; <a href="../../../en/docs/levels/level5.md">Level 5 · Expert</a></p>
<!-- ky-reader:end -->

# Revision 9 · Reading levels

[English overview](../README.md) · [한국어](../../docs/9차%20상세.md) · [All revisions](revisions.md)

[LEVEL 1 - Beginner](#user-content-level-1) · [LEVEL 2 - Explorer](#user-content-level-2) · [LEVEL 3 - Practitioner](#user-content-level-3) · [LEVEL 4 - Advanced](#user-content-level-4) · [LEVEL 5 - Expert](#user-content-level-5)

<div id="level-1"></div>

## LEVEL 1 - Beginner

[Previous: revision 8](../../../en/docs/revisions/revision-8.md#user-content-reading-level-1) · [Same level in Korean](../../docs/9%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-1)

**Read the dashboard as an instrument panel.**

The engine works separately. A connected screen can show training waiting for new data; that is different from a failed connection.

Saved weights are learned numbers, not every calculation held in memory.

| Feature | How to read it | Important boundary |
| :--- | :--- | :--- |
| **Execution roles** | The screen is revision 9; collection, learning and paper trades stay in revision 6; revision 8 is a separate comparison. | Keep the existing six research-process identities and sources; opening the screen must not restart them. |
| **Navigation and themes** | Choose a category and light or dark theme without opening another research process. | The reference revision 12 layout is retained; revision 18 contributes observed capacity, stages and ETA only.<br>Actual light/dark/mobile rendering remains unverified. |
| **Training progress and ETA** | Show completed steps divided by total steps only when both numbers exist.<br>Waiting does not mean 0% complete. | Disable ETA for no training, stop, pause, errors, stale observations or connection failure.<br>Rate extrema plus margins form an estimate, not a statistical confidence interval or completion promise. |
| **Capacity and stages** | The capacity number is free space; its bar is the free fraction.<br>The four stages show their latest observed states. | Collection, training, validation and paper operation have different workloads.<br>Stage count is not an overall completion denominator. |
| **Charts and tables** | Read the date, method and value for a real plotted point; filter the trade table by buy or sell. | Use only the ETF API historical policy index.<br>It is not realized profit in the original account. Do not interpolate missing measurements or substitute another project’s figures. |
| **Screen connection** | The screen normally checks once per second.<br>Failed queries leave the last value visible with a connection warning. | One-second polling does not imply one-second source data or learning updates.<br>A DOM contract is not a rendered-browser check. |
| **Pause and resume** | Pause freezes the same program in memory and resume returns to that same run. | Verify PID, creation time, script and run ID.<br>Roll back if the boundary changes; compensate a partial resume failure. Collection I/O completion is not guaranteed and expired connections may retry. |
| **Stop and new start** | Stop records a request to finish.<br>New start creates a new run from the last completed model after the previous run exits. | Persist stop intent before resuming frozen memory for cooperative exit.<br>Dashboard startup and automatic retries never clear user STOP. New start does not restore unfinished calculations. |
| **Control protection** | Commands are accepted only for the expected owned program, with confirmation and duplicate-request protection. | Parent launcher and actual Python are not controlled twice; when a worker is absent, an owned supervisor still counts as the running instance.<br>Test with isolated processes rather than interrupting real research. |
| **Recovery and learning counts** | Current operation reuses completed weights. New-fit and restore counts are uninstrumented, not zero. | Isolated synthetic-model checks do not integrate Chronos mid-optimizer recovery or its scheduling rules.<br>The operating adapter remains unapplied; never infer exact continuation of an unfinished fit. |
| **Validation and outcomes** | The dashboard uses a paper account; it does not send real brokerage orders or prove an investment gain. | Compare pre/post worker PID, creation time, training sources, accepted checkpoint and STOP intent.<br>Security-blocked browser checks remain unverified. Neither loss reduction nor an advantage over holding has been established. |

[한국어 · LEVEL 1](../../docs/읽기안내/레벨1.md) · [Project · same level](../../../docs/읽기안내/레벨1.md) · [Profile · same level](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨1.md) · [Full comparison](../../docs/9차%20전체%20비교.md)

<div id="level-2"></div>

## LEVEL 2 - Explorer

[Previous: revision 8](../../../en/docs/revisions/revision-8.md#user-content-reading-level-2) · [Same level in Korean](../../docs/9%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-2)

Follow collection → accepted-model forecasting → bounded training → validation → paper operation in revision 6.

Revision 8 observes separate fixed comparison rules.

Revision 9 reads their state and forwards guarded control requests, so observation time, data time and saved-model time can differ.

| Feature | How to read it | Important boundary |
| :--- | :--- | :--- |
| **Execution roles** | The screen is revision 9; collection, learning and paper trades stay in revision 6; revision 8 is a separate comparison.<br>Check the port-8879 server separately from the research workers. | Keep the existing six research-process identities and sources; opening the screen must not restart them. |
| **Navigation and themes** | Choose a category and light or dark theme without opening another research process.<br>Categories use URL hashes and an ETF-specific saved theme setting. | The reference revision 12 layout is retained; revision 18 contributes observed capacity, stages and ETA only.<br>Actual light/dark/mobile rendering remains unverified. |
| **Training progress and ETA** | Show completed steps divided by total steps only when both numbers exist.<br>Waiting does not mean 0% complete. Estimate a remaining-time range only after enough changes in observed step count. | Disable ETA for no training, stop, pause, errors, stale observations or connection failure.<br>Rate extrema plus margins form an estimate, not a statistical confidence interval or completion promise. |
| **Capacity and stages** | The capacity number is free space; its bar is the free fraction.<br>The four stages show their latest observed states. C/E free bytes are shown in decimal MB, GB and TB; 1 GB is one billion bytes. | Collection, training, validation and paper operation have different workloads.<br>Stage count is not an overall completion denominator. |
| **Charts and tables** | Read the date, method and value for a real plotted point; filter the trade table by buy or sell.<br>Focus, arrow keys, click or touch open a point card; Escape closes it. Tables scroll inside their section. | Use only the ETF API historical policy index.<br>It is not realized profit in the original account. Do not interpolate missing measurements or substitute another project’s figures. |
| **Screen connection** | The screen normally checks once per second.<br>Failed queries leave the last value visible with a connection warning. Only one status request is in flight at a time. Compare screen time, data time and saved-model time. | One-second polling does not imply one-second source data or learning updates.<br>A DOM contract is not a rendered-browser check. |
| **Pause and resume** | Pause freezes the same program in memory and resume returns to that same run.<br>Pause is allowed only at the supported training-wait boundary; the training-active button is disabled. | Verify PID, creation time, script and run ID.<br>Roll back if the boundary changes; compensate a partial resume failure. Collection I/O completion is not guaranteed and expired connections may retry. |
| **Stop and new start** | Stop records a request to finish.<br>New start creates a new run from the last completed model after the previous run exits. Read the confirmation and check completion status before explicitly requesting a new start. | Persist stop intent before resuming frozen memory for cooperative exit.<br>Dashboard startup and automatic retries never clear user STOP. New start does not restore unfinished calculations. |
| **Control protection** | Commands are accepted only for the expected owned program, with confirmation and duplicate-request protection.<br>Check the fixed allowed script, owned instance, host, same origin and command token. | Parent launcher and actual Python are not controlled twice; when a worker is absent, an owned supervisor still counts as the running instance.<br>Test with isolated processes rather than interrupting real research. |
| **Recovery and learning counts** | Current operation reuses completed weights.<br>New-fit and restore counts are uninstrumented, not zero. The separate strict recovery library checks model and preprocessing files plus input, code, split, settings, seed and runtime. | Isolated synthetic-model checks do not integrate Chronos mid-optimizer recovery or its scheduling rules.<br>The operating adapter remains unapplied; never infer exact continuation of an unfinished fit. |
| **Validation and outcomes** | The dashboard uses a paper account; it does not send real brokerage orders or prove an investment gain.<br>Separate control regression, isolated process/HTTP boundaries, capacity and JavaScript contracts from real browser rendering. | Compare pre/post worker PID, creation time, training sources, accepted checkpoint and STOP intent.<br>Security-blocked browser checks remain unverified. Neither loss reduction nor an advantage over holding has been established. |

[한국어 · LEVEL 2](../../docs/읽기안내/레벨2.md) · [Project · same level](../../../docs/읽기안내/레벨2.md) · [Profile · same level](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨2.md) · [Full comparison](../../docs/9차%20전체%20비교.md)

<div id="level-3"></div>

## LEVEL 3 - Practitioner

[Previous: revision 8](../../../en/docs/revisions/revision-8.md#user-content-reading-level-3) · [Same level in Korean](../../docs/9%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-3)

Open the final-folder dashboard launcher and check port 8879, connection state, data timestamp and training state before using controls.

Read confirmation dialogs. After a failed query, wait for fresh observations instead of repeatedly submitting commands.

| Feature | Procedure or mechanism | Condition and validation boundary |
| :--- | :--- | :--- |
| **Execution roles** | Check the port-8879 server separately from the research workers. | Keep the existing six research-process identities and sources; opening the screen must not restart them. |
| **Navigation and themes** | Categories use URL hashes and an ETF-specific saved theme setting. | The reference revision 12 layout is retained; revision 18 contributes observed capacity, stages and ETA only.<br>Actual light/dark/mobile rendering remains unverified. |
| **Training progress and ETA** | Estimate a remaining-time range only after enough changes in observed step count. | Disable ETA for no training, stop, pause, errors, stale observations or connection failure.<br>Rate extrema plus margins form an estimate, not a statistical confidence interval or completion promise. |
| **Capacity and stages** | C/E free bytes are shown in decimal MB, GB and TB; 1 GB is one billion bytes. | Collection, training, validation and paper operation have different workloads.<br>Stage count is not an overall completion denominator. |
| **Charts and tables** | Focus, arrow keys, click or touch open a point card; Escape closes it.<br>Tables scroll inside their section. | Use only the ETF API historical policy index.<br>It is not realized profit in the original account. Do not interpolate missing measurements or substitute another project’s figures. |
| **Screen connection** | Only one status request is in flight at a time. Compare screen time, data time and saved-model time. | One-second polling does not imply one-second source data or learning updates.<br>A DOM contract is not a rendered-browser check. |
| **Pause and resume** | Pause is allowed only at the supported training-wait boundary; the training-active button is disabled. | Verify PID, creation time, script and run ID.<br>Roll back if the boundary changes; compensate a partial resume failure. Collection I/O completion is not guaranteed and expired connections may retry. |
| **Stop and new start** | Read the confirmation and check completion status before explicitly requesting a new start. | Persist stop intent before resuming frozen memory for cooperative exit.<br>Dashboard startup and automatic retries never clear user STOP. New start does not restore unfinished calculations. |
| **Control protection** | Check the fixed allowed script, owned instance, host, same origin and command token. | Parent launcher and actual Python are not controlled twice; when a worker is absent, an owned supervisor still counts as the running instance.<br>Test with isolated processes rather than interrupting real research. |
| **Recovery and learning counts** | The separate strict recovery library checks model and preprocessing files plus input, code, split, settings, seed and runtime. | Isolated synthetic-model checks do not integrate Chronos mid-optimizer recovery or its scheduling rules.<br>The operating adapter remains unapplied; never infer exact continuation of an unfinished fit. |
| **Validation and outcomes** | Separate control regression, isolated process/HTTP boundaries, capacity and JavaScript contracts from real browser rendering. | Compare pre/post worker PID, creation time, training sources, accepted checkpoint and STOP intent.<br>Security-blocked browser checks remain unverified. Neither loss reduction nor an advantage over holding has been established. |

[한국어 · LEVEL 3](../../docs/읽기안내/레벨3.md) · [Project · same level](../../../docs/읽기안내/레벨3.md) · [Profile · same level](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨3.md) · [Full comparison](../../docs/9차%20전체%20비교.md)

<div id="level-4"></div>

## LEVEL 4 - Advanced

[Previous: revision 8](../../../en/docs/revisions/revision-8.md#user-content-reading-level-4) · [Same level in Korean](../../docs/9%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-4)

Review server.py, controls.py, recovery.py and web assets separately.

The server loads revision 6 read functions under a separate module name.

Controls bind requests to owned process identity; recovery.py is an isolated library, not a deployed Chronos optimizer-state adapter.

| Feature | Design and mechanism | Failure handling and trade-off |
| :--- | :--- | :--- |
| **Execution roles** | server.py loads revision 6 read functions under a distinct package name and reads revision 8 comparison JSON.<br>Revision 9 startup never starts or stops research. | The final launcher removes --continuous and starts only the dashboard; revision 6 sources and running PIDs are preserved. |
| **Navigation and themes** | unified-design.css maps existing tokens to the revision 12 reference layout. theme-init.js reads the theme before first paint; design.js binds hashes, menus and panels. | Use the full-width header and in-content categories.<br>Revision 12 supplies typography, selectors and cards; revision 18 adds observed capacity/stage visualization. Rendered-browser checks remain separate. |
| **Training progress and ETA** | Progress stores actual step observations tied to round and started_at, updating rates only when the step changes. | Clear samples when the state or run changes; exclude long-stalled observations.<br>An unknown total produces percent=null; a continuously operating system has no invented overall endpoint. |
| **Capacity and stages** | shutil.disk_usage reads C/E total, free and used bytes every 30 seconds.<br>Render the free fraction and each stage’s last observed state. | Handle OSError per disk without breaking the remaining status response.<br>MB/GB/TB are decimal; freeze the raw stage detail while its disclosure is open. |
| **Charts and tables** | drawHistory maps valid observations to SVG paths and circles. stableContent avoids replacing unchanged history DOM; roving focus opens point cards. | Break paths at missing values and state that dates use categorical spacing.<br>A focusin guard prevents Escape focus return from reopening a card. Preserve trade pagination and filters. |
| **Screen connection** | fetchState shares its in-flight Promise, uses no-store and a 10-second timeout, and preserves the original response and last valid display. | Failed requests disable controls and ETA.<br>Server freshness and source data time are distinct; comparison age over 120 seconds is displayed separately. |
| **Pause and resume** | Controller verifies the supported wait boundary synchronously and checks again around suspend.<br>After partial resume failure it re-suspends already released targets and records failure. | Reject changed PIDs, creation times or scripts.<br>Waiting is not a collection-I/O completion boundary; the guarantee is preservation of the same process memory. |
| **Stop and new start** | Atomically save the stop file before resuming paused_targets for cooperative exit.<br>New start requires no owned run, is_busy=false and a completed-weight check. | Restore STOP if process creation fails.<br>Legacy checks cover listed hashes and configuration existence, not full code, environment or optimizer recovery. |
| **Control protection** | Use exact Origin/Host, X-Command-Token, strict action/run_id JSON and a command mutex.<br>Exclude parent launchers when identifying workers or a waiting supervisor. | No arbitrary-PID termination is supported.<br>Reject stale state, duplicate commands and changed instances. Never clear user STOP automatically. |
| **Recovery and learning counts** | recovery.py binds caller context, preprocessing, the complete model-file inventory and a receipt fingerprint. cached_fit reuses only completed models under identical declared conditions. | The caller is responsible for truthful input/code/split/settings/seed/runtime collection.<br>Synthetic checks do not integrate actual Chronos scheduling, rounds or mid-fit recovery; fit counts remain uninstrumented. |
| **Validation and outcomes** | Check execution, HTTP boundaries, raw diffs, static contracts and real isolated processes independently.<br>Compare six research instances, thirteen training sources, STOP and the completed pointer. | Actual rendered-browser QA, deployed Chronos optimizer recovery, return superiority and real brokerage execution are outside those checks.<br>Repository publication and queue registration require their own evidence. |

[한국어 · LEVEL 4](../../docs/읽기안내/레벨4.md) · [Project · same level](../../../docs/읽기안내/레벨4.md) · [Profile · same level](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨4.md) · [Full comparison](../../docs/9차%20전체%20비교.md)

<div id="level-5"></div>

## LEVEL 5 - Expert

[Previous: revision 8](../../../en/docs/revisions/revision-8.md#user-content-reading-level-5) · [Same level in Korean](../../docs/9%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-5)

Audit ownership and state transitions before interpreting results.

A fingerprint binds sorted owned PIDs, creation times and scripts. Reject changed instances, duplicate commands and stale observations.

Persist stop intent before releasing suspended memory. No profitability, real-broker execution or rendered-browser claim follows from isolated contract tests.

| Feature | Quantitative implementation contract | Evidence boundary and falsification condition |
| :--- | :--- | :--- |
| **Execution roles** | Separate engine 6, comparison 8 and display/control 9.<br>Deployment replaces the single port-8879 listener while preserving worker/supervisor/comparison PID, creation time and argv. | No research-start function runs at server boot.<br>Preserve pre/post hashes of thirteen revision 6 sources, the latest pointer and STOP as separate evidence. |
| **Navigation and themes** | Apply the revision 12 full-width gradient header, 218px in-content navigation, 22/25/16px title hierarchy and NanumGothic 700; URL hash and theme persistence are separate. | Revision 18 adds only observed capacity, stages, comparison and timing.<br>Source/CSS contracts and matching HTTP bytes do not establish rendering, contrast or 200% zoom correctness. |
| **Training progress and ETA** | Show 100 × step/total only for valid integer step and total with 0 ≤ step ≤ total.<br>Retain at most eight changed-step observations for the same round/started_at; adjacent step/time differences yield rates. | Require at least three samples, two positive rates and a last increase within 15 seconds.<br>Lower ETA = remaining/max(rate) × 0.8; upper = remaining/min(rate) × 1.2. This is not a statistical confidence interval. Remove paused/stopped/failed/stale cases. |
| **Capacity and stages** | Read C/E OS disk_usage every 30 seconds and show free/total.<br>Use 1000³ and 1000⁴ for GB/TB, preserving actual numerators and denominators. | Exclude a failed disk item individually.<br>Four latest stage states represent unequal workloads; never combine their count into completion or ETA. Keep expanded raw details stable. |
| **Charts and tables** | Only finite portfolio/benchmark/rebalance observations become historical-policy-index SVG paths/circles.<br>Break at missing values and disclose categorical date spacing. | Delayed regular-session one-minute-bar paper fills and historical policy indices are distinct evaluations.<br>Point cards contain actual date, method and raw value. Keyboard/click/touch and Escape-return guards have contract tests; real browser QA remains incomplete. |
| **Screen connection** | Share the state Promise, request no-store, use a 10-second timeout and require server age < 5 seconds with no error for control freshness. Mark comparison age > 120 seconds separately. | Server observation, as_of, training completion and weights saved_at describe different events.<br>One-second polling does not prove one-second production input or a new fit. |
| **Pause and resume** | Combine sorted owned-target identities into run_id and distinguish reused PIDs by creation time.<br>Accept pause only in the wait state with next_run_at; roll back if the boundary changes after suspend. | After partial resume failure, suspend already released targets again; record failed rollback as partial_error.<br>Memory preservation is neither complete GPU/network-I/O quiescence nor a disk checkpoint. |
| **Stop and new start** | Atomically persist STOP before resuming paused memory.<br>An explicit new start checks no owned run and is_busy=false, then legacy listed tensor SHA and configuration existence. | Delete STOP only inside an explicit restart command and restore it if Popen fails.<br>Legacy weights lack a complete provenance receipt, so do not label this optimizer/code/environment restoration. |
| **Control protection** | Bind to 127.0.0.1, enforce exact Host/Origin, a session command token, constrained JSON keys/size, a command mutex and fixed script paths.<br>A supervisor in backoff still counts as running when its worker is absent. | Remove venv-launcher/actual-Python parent duplication.<br>Changed instances, stale state and duplicate commands fail closed. Design tests do not control actual research targets. |
| **Recovery and learning counts** | Validate caller context(input/code/split/settings/seed/runtime), preprocessing, all model-file bytes/SHA and receipt fingerprint.<br>Reject empty outputs, tampering and changed conditions. | Context equality does not prove external provenance.<br>Synthetic-model serialization/reuse and preprocessing-change checks do not establish actual Chronos scheduling, round or optimizer recovery. Operational new-fit/reused-fit counters are uninstrumented; a round identifier such as 3029 is not a substitute count. |
| **Validation and outcomes** | Separate control regression, isolated boundaries, HTTP/Origin, actual isolated processes, UI contracts, full-diff reconstruction and served-byte/source preservation.<br>Revision 8 uses equal starting holdings/cash/exchange rate and fixed cost assumptions. | Regression success does not prove improved returns.<br>Compare period, costs, drawdown and excess over holding without automatically promoting the original account policy. Rendering, brokerage fills, full learning recovery and repository remote/queue completion require separate verification. |

[한국어 · LEVEL 5](../../docs/읽기안내/레벨5.md) · [Project · same level](../../../docs/읽기안내/레벨5.md) · [Profile · same level](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨5.md) · [Full comparison](../../docs/9차%20전체%20비교.md)
