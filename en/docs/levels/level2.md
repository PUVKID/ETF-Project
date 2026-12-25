<!-- portfolio-doc-nav:start -->

[Project overview](../../README.md) · [한국어](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=ETF-Project&view=level&level=2)

**Reading levels** · [1 Beginner](level1.md) · **2 Explorer** · [3 Practitioner](level3.md) · [4 Advanced](level4.md) · [5 Expert](level5.md)

<!-- portfolio-doc-nav:end -->

# ETF Simulation · Level 2 — Explorer

Chronos-2 produces a forecast from a time series.

The trading rules decide whether that forecast leads to a simulated position.

[Full project guide](../../README.md) · [Korean level 2](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md)

## Follow a forecast to the simulated ledger

| Stage | What to inspect |
| --- | --- |
| Forecast | The last accepted saved model and the latest completed daily observations it can use. |
| Allocation | The common signal date and the portfolio constraints in the policy revision. |
| Pending order | The simulated decision, before any accepted market observation. |
| Fill | The completed, eligible regular-session bar for the documented revision 3 rule. |

In revision 6, skipping or rejecting an additional fit leaves the last accepted model available for operational forecasting. A dashboard refresh and a new model fit are different events.

## Revisions at this reading level

| Revision | Focus |
| --- | --- |
| [Revision 1](../revisions/revision-1.md#user-content-reading-level-2) | Initial forecasting and evaluation |
| [Revision 2](../revisions/revision-2.md#user-content-reading-level-2) | Raw values and keyboard controls |
| [Revision 3](../revisions/revision-3.md#user-content-reading-level-2) | Paper holdings and fill rules |
| [Revision 4](../revisions/revision-4.md#user-content-reading-level-2) | Available history and fixed evaluation windows |
| [Revision 5](../revisions/revision-5.md#user-content-reading-level-2) | Guarded additional training |
| [Revision 6](../revisions/revision-6.md#user-content-reading-level-2) | Operational forecasts without a new fit |
| [Revision 7](../revisions/revision-7.md#user-content-reading-level-2) | Astryx design and Rust themes |
| [Revision 8](../revisions/revision-8.md#user-content-reading-level-2) | Loss attribution and prospective comparison |
| [Revision 9](../../../9%EC%B0%A8/en/docs/reading-levels.md#user-content-level-2) | Dashboard and guarded controls |
