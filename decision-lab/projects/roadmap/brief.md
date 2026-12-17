# Release brief · recover failed checkouts

**User problem** — A shopper whose payment times out needs to know whether it is safe to retry. The team has 14 engineering weeks and 12 design days. Assume these estimates until discovery validates them.

## Scope

The selected bundle uses 13 engineering weeks and nine design days. Start with event logging. Add a retry option only for a confirmed failure, provide address suggestions that the shopper can override and send order alerts after payment confirmation. Defer refunds, pickup slots, gift notes and saved carts. Impact points are a planning proxy, not a revenue forecast.

## Acceptance tests

| Given | When | Expected behavior |
|---|---|---|
| Payment status unknown | A user taps retry | Show pending and reconcile the prior attempt before offering another payment |
| Payment confirmed | A duplicate callback arrives | Record one completed order and send one confirmation |
| Suggested address is wrong | A user selects manual entry | Preserve the manual address through checkout |
| Order events arrive late | An analyst rebuilds the funnel | Deduplicate by attempt ID and order by event time |

## Measurement and rollout

Log checkout_started, address_confirmed, payment_attempted, payment_failed and order_confirmed with anonymous user ID, attempt ID, variant and event time. Exclude personal addresses from telemetry. The primary metric is unique users confirming an order within 24 hours divided by unique users starting checkout. Review duplicate charges and support contacts per 1,000 checkouts separately.

Test failure recovery with five shoppers first. After reconciliation tests pass, launch to 5% of eligible traffic with a randomized holdout. Freeze on a confirmed duplicate charge. Expand only after support reviews and a pre-planned conversion analysis. If address edits do not reduce failed deliveries, re-estimate their impact and rerun the bundle selection.
