# Final launcher and dashboard reading guide

[Project overview](../../../en/README.md) · [Revision index](revisions.md) · [Korean usage record](../../../최종/사용%20안내.md)

Read by level · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

<a id="reading-level-1"></a>

## LEVEL 1 · Beginner

The final launcher opens the revision 9 dashboard. The dashboard displays a simulated account and does not connect to a brokerage account. Opening it leaves an existing user stop in place.

[Read this level in Korean](../../../최종/사용%20안내.md#user-content-reading-level-1)

<a id="reading-level-2"></a>

## LEVEL 2 · Explorer

| Part | Role |
| --- | --- |
| Revision 6 | Collection, model training, and the paper-trading engine |
| Revision 8 | Separate comparison monitoring |
| Revision 9 | Dashboard display, status, and guarded controls |
| Final launcher | Opens the dashboard without clearing a user stop |

[Read this level in Korean](../../../최종/사용%20안내.md#user-content-reading-level-2)

<a id="reading-level-3"></a>

## LEVEL 3 · Practitioner

Read holdings, pending orders, simulated fills and currency exchanges in their own sections. The paper ledger starts with a simulated one million won. The dashboard's one-second status refresh reports application state and does not measure market-data latency or establish real-time quotes.

[Read this level in Korean](../../../최종/사용%20안내.md#user-content-reading-level-3)

<a id="reading-level-4"></a>

## LEVEL 4 · Advanced

The paper-fill rule uses a completed one-minute regular-session candle that begins after the order, with an allowance of up to 20 minutes of delay. The record uses a baseline 0.1% trading fee and separately accounts for assumed currency-conversion and SEC costs. These are simulation assumptions. Compare execution records under the same assumptions before drawing conclusions about results.

[Read this level in Korean](../../../최종/사용%20안내.md#user-content-reading-level-4)

<a id="reading-level-5"></a>

## LEVEL 5 · Expert

Use the [revision 9 comparison](../../docs/9차%20전체%20비교.md) for the dashboard changes, the [earlier assembly record](../../../3차/docs/최종%20구성.md) for the historical configuration, and the [integrated comparison](../../docs/중앙통합비교.md) for the overall scope. Keep prior experiment results separate from the current simulated ledger. The launcher, display, and guarded commands have distinct responsibilities.

[Read this level in Korean](../../../최종/사용%20안내.md#user-content-reading-level-5)
