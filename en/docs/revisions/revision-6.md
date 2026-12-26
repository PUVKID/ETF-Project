# Revision 6 · Operational forecasts without a new fit

[Project overview](../../README.md#all-revisions) · [한국어](../../../6%EC%B0%A8/docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md)

[1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

<a id="reading-level-1"></a>

## LEVEL 1 · Beginner

If an accepted checkpoint is available, forecasts can keep using its saved weights while training waits for new eligible dates or when a proposed update fails validation. An update is rejected if either MAE or MAPE worsens on the same fixed validation observations for the first three ETFs.

[Same level in Korean](../../../6%EC%B0%A8/docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-1) · [Previous: revision 5](revision-5.md#user-content-reading-level-1) · [Next: revision 7](revision-7.md#user-content-reading-level-1)

<a id="reading-level-2"></a>

## LEVEL 2 · Explorer

Training and operational forecasts are separate. The last accepted model reads the latest completed daily bars.

[Same level in Korean](../../../6%EC%B0%A8/docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-2) · [Previous: revision 5](revision-5.md#user-content-reading-level-2) · [Next: revision 7](revision-7.md#user-content-reading-level-2)

<a id="reading-level-3"></a>

## LEVEL 3 · Practitioner

Read the common signal date for order decisions. An update to only some instruments may leave that date unchanged.

[Same level in Korean](../../../6%EC%B0%A8/docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-3) · [Previous: revision 5](revision-5.md#user-content-reading-level-3) · [Next: revision 7](revision-7.md#user-content-reading-level-3)

<a id="reading-level-4"></a>

## LEVEL 4 · Advanced

The policy retains the existing freshness, cash, regular-session and duplicate-fill checks. The first allocation signal for a date is used.

[Same level in Korean](../../../6%EC%B0%A8/docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-4) · [Previous: revision 5](revision-5.md#user-content-reading-level-4) · [Next: revision 7](revision-7.md#user-content-reading-level-4)

<a id="reading-level-5"></a>

## LEVEL 5 · Expert

The original records do not establish the effect of mixing instruments with different latest observation dates. Revision 6 remains the operating engine in the revision 9 dashboard arrangement.

[Same level in Korean](../../../6%EC%B0%A8/docs/6%EC%B0%A8%20%EC%83%81%EC%84%B8.md#user-content-reading-level-5) · [Previous: revision 5](revision-5.md#user-content-reading-level-5) · [Next: revision 7](revision-7.md#user-content-reading-level-5)
