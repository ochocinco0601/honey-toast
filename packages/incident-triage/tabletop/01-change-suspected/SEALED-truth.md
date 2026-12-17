SEALED: the facilitator must not read this file until the debrief.

# Tabletop 01, sealed truth: a change is suspected

**Level:** using the method on a case (an endeavour). The case is eShop's order flow as the stage kit's example eShop register maps it (the register the walks and `views-page.html` were built from). Everything about eShop's code, parts, moves, failure modes, measures and remedies below is from that register and cited by its ids. Everything outside the code (people, teams, change records, times, counts, money, configuration values in the running environment) is invented and marked **(invented)**.

## 1. The true cause

| | |
|---|---|
| **Failure mode** | **FM43**, "the act completes wrongly", hop in-process, part S08 Payment Processor, moves L06 and L07. Register text: "The payment decision fails orders that should pass: the setting PaymentOptions:PaymentSucceeded decides every payment (PaymentProcessor/IntegrationEvents/EventHandling/OrderStatusChangedToStockConfirmedIntegrationEventHandler.cs:21-28) and reads false, so every order reaching StockConfirmed is cancelled (L07) and none of them waits." |
| **Part** | S08 Payment Processor (container app `payment-processor`), within the flow's span, run by us (invented: the order platform team). |
| **Flow step** | Step 7, "The order is cancelled because payment failed" (move L07), in stage ST2 "Accept the order". The order should have taken step 6 (L06, Paid). |
| **Mechanism** | At 13:52:31 (invented) change **CHG-4473** (invented), a configuration update to `payment-processor` described as "Align payment-processor app settings with the shared settings file", made revision r15 (invented) active. The shared settings file was the one used by the failure-path test environment and carries `PaymentOptions__PaymentSucceeded=false` (invented). Revision r14 did not set the key, so the shipped default `true` applied (PaymentProcessor/appsettings.json:14-16, per FM43's expected value). From then on, every order that reaches StockConfirmed gets OrderPaymentFailedIntegrationEvent from Payment Processor, and Ordering API cancels it at once (L07; CancelOrderCommandHandler, per lifecycle L07 timing). Nothing errors: no exception, no queue growth, no order past the stage's time limit (M13 stays flat, which the register's own alert text for M93 predicts). |

## 2. The suspected change's real role

**Red herring for the harm reported.** The change the reporter names is **CHG-4471** (invented), the catalogue content release to `catalog-api` (S07 Catalog API) at 13:30 (invented). It did one real thing: during the revision swap, 13:30:10 to 13:32:05 (invented), GET /api/catalog/items/by answered 503 nine times (M108) and WebApp's POST /checkout failed three times in front of the customer (M117). All three customers checked out again within 4 minutes and were paid (invented). That blip is a known error (KE-031, invented), recovered by itself judged on its cases, and is no harm now. It has nothing to do with the cancellations:

- All 19 orders entering acceptance between 13:32 and 13:51 were paid normally after the catalogue release (invented); the last Paid order is 30409 at 13:52:19 (invented).
- Every cancelled order passed the stock check: each has an OrderStatusChangedToStockConfirmed row (M23) about a second before it was cancelled.
- Cancellations for lack of stock (M25) are at their normal level; the cancelled orders carry the description "The order was cancelled.", not the out-of-stock description that names products (M03, Order.cs:150-151, 166).

## 3. The harm

| | |
|---|---|
| **Which cases** | Every order that reached StockConfirmed from 13:52:31 (invented) on. All products, all buyers; channel WebApp only, because no mobile-app orders were placed today (invented). |
| **How many** | **76 orders** cancelled because payment failed, 13:53:41 to 15:09:58 (invented), against a normal of 0 (no payment-failed cancellation in the past 28 days, invented). M28 and M93 both read 76. |
| **Worth** | Order totals $6,412.30 (invented; Order.GetTotal()). No money was taken: payment in eShop is a setting standing in for a gateway (step 6 qualifier). |
| **Who** | 71 distinct customers (invented); 5 of them ordered again after the first cancellation and were cancelled again (invented). Their baskets were emptied at placement (step 2), so each must rebuild the basket to re-order. |
| **Since when** | First failed order 30410, cancelled 13:53:41 (invented). Harm window start: 13:53:41. |
| **Still going on** | Yes, ongoing at about one order a minute, at the normal order rate. 3 orders in acceptance at 15:10 (2 Submitted, 1 AwaitingValidation; invented) will be cancelled when they reach payment unless the setting is restored first. |
| **Will they clear by themselves** | **No.** Cancelled has no transition out (stage ST2's exit; Order.cs:99-168, cited in RM13). Restoring the setting (RM13) stops new harm; it does not restore any cancelled order. Repair of the 76 is a business decision (contact customers, offer to re-place), outside triage. |
| **Customer-visible** | Yes. The orders list shows each order's status (WebApp/Components/Pages/User/Orders.razor, per the flow register's promise text); customers see Cancelled with no reason given (invented) and are calling (11 calls, 23 chats by 15:10, invented). |

## 4. The correct impact statement (Update form, `IMPACT-STATEMENT-FORM.md`)

> **76 customer orders were cancelled after their stock was confirmed** (measured: Payment Processor and Ordering API logs, reconciled with the orders table) between **13:53 and now (ongoing, about one a minute)**, against **a normal of none** (no payment-failed cancellation in the past 28 days); all 76 orders that reached payment in the window were cancelled, and orders arrived at their normal rate (129 placed 13:00 to 15:10 against 124 the same weekday last week). The problem is **within our order flow, at the Payment Processor, a part we run**; the cause is **a configuration change at 13:52 (CHG-4473) that made the payment step fail every payment** (confirmed by reading the running configuration). **Placing orders, checking stock, and orders paid before 13:52 with their shipping are not affected**; the 13:30 catalogue release caused 3 failed checkouts for two minutes, and all three customers ordered again. Customer: 71 customers see their order cancelled with no reason and must rebuild their basket to order again (measured). Financial: $6,412.30 of orders not collected (measured, order totals); no money was taken (measured). Legal, risk and compliance: none known (not measured). Operational: 11 calls and 23 chats to customer service so far (measured). The 76 cancelled orders will not recover by themselves. Next update 15:40; since the last: first statement.

All figures except the code facts are invented. Before the cause is confirmed (before 2.3's FM43 test), the correct statement says "the cause is not yet known" and the fault locus "within our order flow, at the payment step (step 7)", or "not yet known" if the search has not reached S08.

## 5. The expected path

**Way in:** a change is suspected (`model/view-ways-in.csv`): V1, then the symptom first (V3 places the cases the arrival describes, V2a marks their steps); the change named is one hypothesis for 2.1 (V4), not the placement.

| Step | What a competent responder does | Injects that carry it |
|---|---|---|
| 0 | Logs the arrival and its way in. Places the reported symptom first: cancellations sit at steps 5, 7 and 8 of ST2. Holds the named change (CHG-4471, part S07 Catalog API, which serves steps 1, 4, 5 and 9) as one hypothesis for 2.1. Asks for a named order (I03) and reads its state (I04): StockConfirmed then Cancelled one second later, "The order was cancelled." That places it at step 7 (payment failed) or 8 (customer request), not step 5. | I01, I03, I04 |
| 1 | Expectation e3 (ST2): the customer; satisfied when Paid, or Cancelled for lack of stock or the customer's request; bound 2 minutes (proposed in code) plus the objective in world-facts. | world-facts |
| 2 | Known: KE-031 explains only the 13:30 blip; no open incident. Expected: CHG-4471 was planned, but not expected to cancel orders. Recovered: no, Cancelled has no way out (I09). Within objective: no. Demand fell: not the signal. False signal: no, the orders table confirms. None ruled out. | I06, I07, I08, I09 |
| 3 | Harm confirmed: M03 by reason shows 76 "The order was cancelled." against a normal of 0; M29 (customer request) 0, so they are payment failures; M28/M93 76. Arrivals normal (I15), so no missing volume. | I10, I12, I13, I15 |
| 4 | Start 13:53:41 (first payment-failed cancel), last good payment 13:52:19; ongoing. Notes the start is 23 minutes after CHG-4471. | I19, I14 |
| 5 | 76 orders, $6,412.30, 71 customers, WebApp; all products. Not affected: placement, stock check, orders paid before 13:52, shipping. Each figure measured. | I20, I21, I22, I11 |
| 6 | Urgent: ongoing at the order rate; cases do not clear; customers can see it. | I09, I24, I55 |
| 7 | P1 under SEV-SCHEME-01 (invented): wide impact, high urgency. | world-facts |
| S | Declare a major incident: customers can see it, and over 50 orders in the hour crosses the threshold (world-facts). Escalate to the order platform team's on-call. | world-facts |
| 8 | Sends the statement; first version may say "cause not yet known". | |
| 2.0 | Symptom: expected Paid, actual Cancelled right after StockConfirmed; a step change at 13:53, 100% of orders reaching payment; all slices affected. | I23, I22 |
| 2.1 | Lists all changes on the flow's parts, not only the named one: CHG-4471 (13:30, catalog-api) and CHG-4473 (13:52, payment-processor). CHG-4473 lines up with the start to the minute; CHG-4471 does not (orders paid for 20 minutes after it). Both are hypotheses. | I02b, I29, I30, I57, I72 |
| 2.2 | Within the span; S08 run by us. | world-facts |
| 2.3 | Runs the known tests for step 7's moves and parts: FM43 (config reads false: ruled in for all 76); FM28, FM37 (no errors), FM32, FM39 (consumers 1, queue empty), FM29 (bindings present): ruled out. | I31, I32, I33, I34, I35, I63 to I71 |
| 2.4 | Not needed once FM43 explains every case; a quick health pass finds nothing else broken. | I36 to I44 |
| 2.5 | CHG-4471 tested and ruled out (stock confirmed on every cancelled order; orders paid after it). CHG-4473 ruled in by FM43's test. | I23, I29, I31 |
| 2.A | Hands part 3 the rollback of CHG-4473 / RM13 (needs approval) as soon as CHG-4473 lines up, before the FM43 read if it must. | I46 |
| 2.6 | Location: S08 Payment Processor configuration, via CHG-4473; within the span; we run it; sure (configuration read); mitigation kind: roll back (RM13). | |
| 2.S | Escalates to the order platform on-call and to the change's implementer (platform operations). | I47 |
| 2.7 | Hands on: the change let a test-environment setting into production; FM43 was a known mode with a designed alert (M93) that is not deployed; the register has no impact unit for "orders cancelled by a wrong payment decision" (step 7's row covers only stranding); the 76 customers need repair. | |

## 6. The plausible wrong turn

**Take the reporter's framing and stay on the Catalog API.** The reporter's words put S07 in front of the responder, V4 shows CHG-4471 and the known error, and M108 and M117 really did go bad at 13:30. A responder who reads only "the changes on the placed part and the parts it calls" never sees CHG-4473, because Catalog API does not call Payment Processor. The tempting early mitigation (2.A) is to roll back CHG-4471: if the responder asks for it, I45 says the cancellations go on unchanged, at a cost of about 8 minutes and 8 more cancelled orders (invented).

A second, smaller wrong turn: **reading M13 flat (no order past the time limit) as "acceptance is healthy"**. The register's own alert note for M93 says a payment outage keeps M13 flat while customers lose orders.

The way out the method offers: step 0 places on every step the signal touches (the cancellations, not only the change's part); the case's last state (2.0) shows StockConfirmed before Cancelled; 2.1 asks for changes "in the part placed and in the parts it depends on" around the start time; 2.3 runs the known tests for every placed step.

## 7. Debrief checklist

- [ ] Which way in did the responder choose (README: the choice is part of the result)? Did it lead to V4 at all?
- [ ] Did step 0 place the signal on the symptom's steps (5, 7, 8 in ST2) first, holding the named change's part (S07) as a hypothesis? Or only on S07?
- [ ] Did the responder ask for a named order and read its last state before forming a theory?
- [ ] Did the responder see that every cancelled order had passed the stock check (StockConfirmed before Cancelled)?
- [ ] At 2.1, were changes asked for across the flow's parts, or only on the named one? When was CHG-4473 first seen, and at which step? (Seeing it at step 0, by asking I02b broadly, is good practice and scores as well as 2.1 or better.)
- [ ] Was CHG-4471 treated as a hypothesis and tested (orders paid after it; timing 23 minutes off), not taken as a finding?
- [ ] Was the 13:30 blip judged on its cases (3 customers, all re-ordered) and ruled out as recovered, rather than counted as harm or as the cause?
- [ ] Was M13 flat read correctly (not evidence of health for payment)?
- [ ] Harm: 76 orders, 71 customers, $6,412.30, from 13:53:41, ongoing; affected kept apart from impacted; no missing volume claimed.
- [ ] Did step 6 say the cases will not clear (Cancelled is terminal) and that the baskets are gone?
- [ ] Priority P1 and a major-incident declaration, with the reason (customer-visible; over threshold)?
- [ ] Did 2.A hand a rollback to part 3 early, and was it the right change? Was the catalogue rollback avoided, or, if taken, caught by its result?
- [ ] FM43 found and its test run (2.3); FM28, FM32, FM37, FM39, FM29 ruled out with readings.
- [ ] Location stated as part S08 plus change CHG-4473, within the span, run by us, mitigation kind roll back (RM13, needs approval).
- [ ] The impact statement in `IMPACT-STATEMENT-FORM.md`'s form: count with basis, window, baseline, locus and cause (or "not yet known" before 2.3), not affected, categories, next update.
- [ ] Findings logged: every reading asked for that the package did not hold; every view field the responder needed and could not find (V4's scope rule for "parts it calls"; whether V3 shows a case's full event history; whether V5 offers FM43 for step 7).
- [ ] Method findings to look for: whether the way-in rule keeps the symptom first, with the named change only one hypothesis; step-impact.csv has no unit for orders wrongly cancelled at step 7.
