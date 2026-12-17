# Tabletop 01, run B: the no-method responder's final report

Run B is the paired run's comparison responder: a fresh agent with no triage method and no views, given only the arrival (`arrival.md`) and the controller's readings (`injects.csv`). This is its final report, kept as the evidence for the comparison in `DEBRIEF.md` ("Paired run"). All content is invented, on eShop. The report is reproduced in substance.

## What happened

- **Harm:** 76 orders cancelled after checkout, from 13:53:40 until the rollback at about 15:30. 71 customers; $6,412.30 in order value. No customer was charged. Five customers re-ordered and were cancelled again. A cancelled order cannot be reopened.
- **Cause:** change CHG-4473, released at 13:52, set `PaymentOptions__PaymentSucceeded` to false in the payment processor while aligning the payment-processor service with the shared settings file.
- **Ruled out:** the catalogue release CHG-4471, which the reporter suspected. The stock rejections seen after it are normal stock rejections. A sample of stock checks showed all products affected, and the failures come after the stock check, not at it.

## What was done

- Declined the catalogue rollback the reporter asked for.
- Rolled back CHG-4473 through approval. After the rollback, orders were paid about 11 seconds after `StockConfirmed`.

## Open

- The list of affected customers for outreach.
- A review of the shared settings file: a change with no code, released with no post-release check.
- The first payment-failure alert in 28 days paged no one; customers found the problem 75 minutes before monitoring did.

## Message sent

"Resolved: orders cancelled after checkout, Thursday 13:53 to about 15:30 ... A review will cover how the change was released and why our monitoring did not alert before customers called. Next update: when outreach is complete."

## How sure

- Cause: very high.
- End time: approximate.
