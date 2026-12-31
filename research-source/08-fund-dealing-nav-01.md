# A Fund Has More Than One Clock

*Why tokenised units cannot abolish valuation windows, redemption terms and accounting uncertainty*

Digital Securities Journal — Research preview — December 2026

The promise of continuously transferable fund units is appealing. It suggests that investing can become as convenient as moving a digital asset between accounts. Yet a fund's financial obligations do not run on a single clock. The moment at which an investor submits a subscription, the applicable valuation point, the acceptance of a dealing request, the settlement of cash and the recording of ownership may be different. Tokenisation can improve some of these transitions, but it does not make them identical.

For managers and administrators the question is practical: can the fund explain which value and which rights apply to a request under its governing terms, even when different systems observe different events? The answer matters in calm markets and becomes particularly important when prices move, a valuation is disputed or investors seek to redeem.

## The subscription lifecycle

Consider a fictional daily-dealing fund with a noon cut-off and a 4 p.m. valuation point. A subscription submitted at 11 a.m. may qualify for that day's valuation under the governing documents, while one submitted at 1 p.m. may qualify for a later dealing date. Both submissions could be recorded immediately. Neither submission by itself establishes the final number of units.

If the amount is 1,000 currency units and the applicable net asset value is ten units per share, the illustrative subscription might correspond to 100 units, ignoring fees. If the applicable NAV is instead 12.50, the corresponding quantity is 80 units. The distinction is economically material. A displayed timestamp or preliminary value must not be confused with the terms that determine the applicable price.

The relevant records may include identity and eligibility information, a request, cash confirmation, pricing information, a dealing decision and an update to the register. Different institutions may control the relevant information. A digital architecture needs to represent how those records relate without collapsing them into a single generic status.

## NAV is a calculation with a context

Net asset value reflects assets and liabilities under the fund's valuation and accounting policies. For a portfolio of highly liquid quoted assets, the prices used may be available promptly. For private assets, loans or positions in disrupted markets, valuation may depend on estimates, less frequent observations or specialist input. These are not simply technology problems.

Suppose a fictional fund holds an asset valued at 100 currency units, but the latest relevant valuation is disputed. A system that silently substitutes a more familiar price may alter the value used for dealing. A system that displays the disputed value without distinguishing its uncertainty may mislead operational users. The fund's valuation policy and responsible parties determine how the situation should be treated.

The most helpful information can be ordinary: the date of a valuation, its source, whether it is preliminary or final under policy, and whether a later event changes the reliance that can be placed on it. These fields provide context for decisions and make downstream reconciliation more intelligible.

A tokenised fund does not need to encode sensitive portfolio information in public. A manager can maintain an authorised accounting process while making relevant unit-level information available to permitted parties. The obligations associated with confidentiality do not disappear because a new representation is introduced.

## Redemption exposes the real liquidity constraint

A fund may permit daily requests while holding assets that cannot always be sold immediately at their stated valuation. When an investor redeems, the fund may need to generate cash, draw on a reserve or use another method allowed by its documents and applicable law. Moving a fund token does not generate that cash.

Consider a straightforward illustration. A fund with 1,000 units of assets holds 100 in immediately available cash. Investors request redemption of 200 units of value. Unless additional cash is available, the fund must obtain funds from its other assets or apply the relevant dealing policy. Even with an accurate NAV calculation, the timing of actual proceeds remains important.

The International Organization of Securities Commissions' 2025 guidance for open-ended funds stresses consideration of portfolio liquidity and consistency with subscription and redemption arrangements. Liquidity tools depend on applicable law and fund terms. The practical lesson is that liquidity needs to be evaluated as a property of the assets and the fund's obligations, not inferred from the transfer speed of its digital units.

This distinction also matters to the investors who remain. If a fund incurs special liquidation costs to satisfy an exiting investor and those costs are not appropriately accounted for, remaining investors may bear an unfair share. A dealing process must consider how costs and incentives are distributed.

## Distribution and operational access

Tokenised unit structures may support new distribution channels, including wallets under defined permissions. A platform supporting such distribution should identify who is responsible for onboarding, the authoritative ownership records and the process for changing or redeeming holdings. It should also be clear whether a token is the actual fund unit under the chosen legal arrangements or represents a third-party claim linked to one.

In December 2026, an incoming request on the SEC website concerning contemplated tokenised exchange-traded funds described a proposed division of responsibilities among transfer agents and controls for authoritative ownership records. An incoming request describes a party's proposed arrangements, not regulatory approval of every comparable structure. It illustrates why a tokenised share system must be considered in relation to the transfer agents and recordkeeping arrangements that support it.

Managers should ask technology providers whether they can reconcile total units outstanding, account for conversions between forms of ownership and explain how they treat a correction. These are business requirements, not merely programming tasks.

## Why an administrator cares

A fund administrator may not require a new digital asset to benefit from better operations. An initial product could import permitted, anonymised dealing records and compare expected unit movements, confirmed cash and the register. It can show inconsistencies by category and support human review. A controlled evaluation can measure review time, the cost of repeated reconciliation and the accuracy of exception identification.

Established administration software already performs many of these functions. The question is whether a new integration can reduce manual work where conventional and tokenised systems meet. A replacement for the entire accounting platform is unlikely to be the smallest credible first offer.

The counterargument is that a shared platform could eliminate redundant records. In some arrangements that may be possible, but legal and institutional responsibilities still need to be identified. A new system should demonstrate which sources can genuinely be consolidated and which must remain separate or independently observed.

## The importance of the fund's dealing terms

A dealing policy typically defines which requests qualify for a valuation and how they are processed under normal or exceptional circumstances. A digital service should not determine those outcomes from a timestamp alone. A request might be received before a cut-off but lack required information; a payment might arrive in a different settlement period; or an operational disruption might trigger a process specified in the documents. The relevant policy may vary by fund and jurisdiction.

A transparent interface can help investors distinguish submission, acceptance and completion. Submission shows that a request has been made. Acceptance may show that the responsible party has accepted it under specified terms. Completion may require separate financial and administrative actions. These distinctions can reduce confusion when investors interact with systems built around the expectation of immediate digital feedback.

