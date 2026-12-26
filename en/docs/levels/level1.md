<!-- portfolio-doc-nav:start -->

[Project overview](../../README.md) · [한국어](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=ETF-Project&view=level&level=1)

**Reading levels** · **1 Beginner** · [2 Explorer](level2.md) · [3 Practitioner](level3.md) · [4 Advanced](level4.md) · [5 Expert](level5.md)

<!-- portfolio-doc-nav:end -->

# ETF Simulation · Level 1 — Beginner

**This is a simulation.**

A price forecast, an order and a holding describe different stages.

[Full project guide](../../README.md) · [Korean level 1](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md)

## Read the paper account in order

A forecast estimates a future value. A proposed paper order is a simulated decision. A fill updates the simulated holdings and cash only after a new quote passes the paper execution rules. The account retains its simulated KRW balance while it waits for a valid exchange rate.

Start with the observation date, then check pending orders, fills, holdings and cash. On the revision 9 dashboard, a connected display can show that training is waiting for new data. Its one-second refresh applies to the status display; forecasts and paper fills have their own conditions. Revision 6 supplies the operating engine, and revision 8 keeps a separate comparison. No live brokerage orders are connected.

## Revisions at this reading level

| Revision | Focus |
| --- | --- |
| [Revision 1](../revisions/revision-1.md#user-content-reading-level-1) | Initial forecasting and evaluation |
| [Revision 2](../revisions/revision-2.md#user-content-reading-level-1) | Raw values and keyboard controls |
| [Revision 3](../revisions/revision-3.md#user-content-reading-level-1) | Paper holdings and fill rules |
| [Revision 4](../revisions/revision-4.md#user-content-reading-level-1) | Available history and fixed evaluation windows |
| [Revision 5](../revisions/revision-5.md#user-content-reading-level-1) | Guarded additional training |
| [Revision 6](../revisions/revision-6.md#user-content-reading-level-1) | Operational forecasts without a new fit |
| [Revision 7](../revisions/revision-7.md#user-content-reading-level-1) | Astryx design and Rust themes |
| [Revision 8](../revisions/revision-8.md#user-content-reading-level-1) | Loss attribution and prospective comparison |
| [Revision 9](../../../9%EC%B0%A8/en/docs/reading-levels.md#user-content-level-1) | Dashboard and guarded controls |
