An agent backed by a financial portfolio could nevertheless be useful if the owner has a real reason to distinguish a constrained operating subsidy from the broader balance sheet. One could envision a research system whose operators agree a finite budget sourced from legitimately available receipts, with expenditure stopped or reduced if those receipts are unavailable. The relevant promise is limited authority, not permanent funding.

## A delegation can be narrow without being brittle

The most useful way to think about autonomy is as delegation for a purpose. An owner may permit an agent to acquire a particular class of service while prohibiting it from transferring funds for unrelated reasons. A portfolio manager might be allowed to rebalance within an agreed mandate but not to make withdrawals to personal wallets. Different operations may require different levels of assurance depending on their impact.

A very narrow permission can reduce the immediate scope of abuse. It can also produce brittleness. If every permissible vendor, resource and price is fixed forever, the agent cannot adapt when a service goes offline or changes its terms. Conversely, a general permission to buy anything that advances an abstract goal is too diffuse for a reliable computational control.

An effective institutional mandate therefore requires a relationship between economic intent and the permitted actions, with an explicit escalation path for decisions outside the mandate. In a conventional firm, such escalation is part of authority management: an employee may request a budget increase or refer a new type of contract to legal review. An autonomous system needs a comparable process when its instructions are no longer adequate.

The institution must also decide when the approved activity ceases to be authorised. A service can remain active after the employee who authorised it leaves the organisation. Credentials can be compromised. A transaction approved under yesterday's policy may be inconsistent with today's obligations. The authority to run a service and the financial authority to make a purchase should not be treated as permanent merely because a software key remains usable.

It is important to avoid a simplistic conclusion that adding a human approval to every consequential action will solve the problem. Humans face information asymmetry, high volumes and limited review time; an approving person may lack the expertise or context needed to evaluate a particular request. Good controls should present a meaningful decision at appropriate times, with responsibility assigned to people capable of making it. The goal is not to turn a human into an indiscriminate confirmation button.

## Outcomes that are not known are not failures

Payment systems face a familiar distributed-systems problem: information can be delayed or unavailable. A buyer may have submitted an instruction and lost the network connection before receiving confirmation. Its agent might interpret the timeout as a failure and submit a new instruction. The original payment may, however, have succeeded.

Traditional payment organisations treat reconciliation as a distinct function for good reason. A transaction progressing through a network may have different states before the recipient is finally entitled to dispose of its proceeds. A liability to the merchant may also be distinct from the technical fact that some assets were transferred to an address. Refunds, chargebacks or contract disputes can create further states depending on the payment arrangement.

For autonomous systems, this distinction is unusually important. A human noticing conflicting payment notifications can investigate before authorising another transaction. A poorly designed agent may simply infer that its desired task remains incomplete and try again. The scale of automated requests increases the potential for economically significant duplication or for an agent to consume resources while repeatedly making no progress.

The appropriate response to an uncertain transaction is not always to block indefinitely. An operator needs a resolution process and reliable evidence from the relevant rail or counterparty. It is possible to design safe idempotent operations and reconciliation procedures; it is not safe to assume that every provider or chain offers identical semantics, or that silence alone is evidence of failure.

A financially responsible system should expose such uncertainties to appropriate reviewers rather than converting them into false certainty. This principle applies even when the amount of a single transaction is small. A service making thousands of requests over time must deal with accumulated commitments and aggregate error rates, not just the maximum size of an individual payment.

## Accountability in an organisation with multiple agents

An additional temptation is to regard the agent as a single economic actor. A practical automated enterprise may contain several agents, models and services, each performing part of the work. It may have multiple investment research functions, an execution operator, a risk evaluator, a compliance service and a cash-management process. The organisation should not allow all of them to act as though they own the same balance.

In conventional financial institutions, segregation of duties is a means of controlling conflicts, errors and misconduct. Applying this insight to software does not require believing that an agent has human legal personality or intention. It requires recognising that different computational processes can have different access, authority and incentives, and that their outputs may ultimately cause changes in the same economic accounts.

Separate roles also improve attribution. If an investment model recommends a transaction but a risk control blocks it, the organisation should not confuse the recommendation with a completed trade. If a service provides information which another service uses to initiate payment, the party responsible for checking the information can differ from the party responsible for releasing funds.

Performance evaluation needs similar care. An agent presenting a profitable simulated trading record does not demonstrate that it will perform equally well with real transactions, changing markets and operational constraints. A track record should indicate what was measured, on which data, with which costs and against which comparison. A credential based on that track record can establish the provenance of an assessment, but should not be represented as a guarantee of future quality.

This is one reason a marketplace of investment agents is not merely a catalogue of rankings. Real institutional adoption depends on clear authority, separation of responsibility, oversight, conflicts management and reproducible evidence. Software can help make these functions more efficient without displacing the responsible legal entities.

## An investment portfolio is not a wallet with a better interface

Tokenisation makes the marriage of investment assets and automated payments technically attractive, because both may be represented in programmable environments. It also makes it easier for an inexperienced operator to overlook the distinct rights attached to the assets.

The SEC staff statement of January 2026 distinguishes issuer-sponsored tokenised securities from various third-party models; some third-party representations may confer different rights or risks from those of the underlying equity [2]. A corporate or agent treasury that acquires such assets must understand its actual exposure and exit procedure. It cannot infer that the instrument provides the same rights as an identically named conventional share. Nor does a token's transferability imply that any holder may legally participate in every related market.

As an illustrative case, a liquidity provider that receives fees on a tokenised-stock trading venue has performed a market-making activity and remains exposed to the valuation and liquidity of its positions. A cash balance received in fees and an unrealised price increase in the portfolio are not the same source of operating funds. Capital allocated to acquire those positions may be subject to loss, and a subsequent adverse market could remove the economically available surplus.

