# The Rights After the Closing

*Corporate actions are the operating test of tokenised securities*

Digital Securities Journal — Research preview — December 2026

Most demonstrations of a digital security focus on its creation or transfer. The life of a security nevertheless extends far beyond those events. An issuer may declare a dividend, change its capital structure, offer shareholders a choice during a reorganisation, or announce a redemption. The holder's experience depends on who recognises the right, when it is measured, how the information reaches intermediaries and who performs the resulting obligation.

Corporate actions are therefore a useful test of tokenisation. A transaction may be easily transferable but difficult to administer over years of changes. The opportunity is to make the responsibilities associated with the instrument explicit, and to improve the movement of trustworthy information through the organisations that perform them.

## One announcement, many consequences

Take a fictional issuer that declares an ordinary cash dividend of 40 cents per share, with a record date of 15 March and payment on 1 April. A holder of 100 eligible shares may have a gross entitlement of 40 currency units, before any relevant deductions. A second notice might show 45 cents or a different payment date. Those differences matter even if the two notices use the same issuer name.

In a chain of service providers each organisation must determine which version it is relying on. A party that reads an earlier announcement may calculate an incorrect amount. A payment date interpreted in a different time convention may alter operational instructions. An apparently minor formatting issue can obscure whether an amount is stated per share, per hundred shares or for the full holding.

A useful workflow distinguishes announcements from events that have been confirmed for processing, and distinguishes expected entitlements from payments actually made. A corrected announcement should not be treated as a wholly unrelated event merely because a date or amount has changed. Equally, a status marked as corrected should not be used without determining what the change affects.

DTCC describes its corporate actions services as covering announcements, elections, entitlements, payments and reporting, including distribution and reorganisation events. Its 2026 discussion of ISO 20022 identifies a practical problem: a common messaging language is valuable, but consistent interpretation and execution remain necessary. That observation is equally applicable to emerging tokenised markets.

## The record date is not the payment date

A security may change hands between an announcement and its record date, or between the record date and payment. The person eligible for a distribution is determined under the relevant rules and contractual arrangements, not simply by whoever happens to own a token when cash is sent.

Consider a simplified snapshot: Alice has 100 units and Bob has 50 eligible units at the record point. A later transfer does not automatically change the historical entitlement. If an amended notice changes the per-unit amount, the correct record population and the applicable amended terms both need to be considered. The business must know whether subsequent adjustments are required and who is authorised to make them.

This example is deliberately simplified. Actual markets may apply record-date rules, ex-date conventions, intermediary arrangements, tax and other requirements. A design cannot infer those requirements from the fact that a token transfers. It should capture and follow the relevant external rules.

The challenge becomes especially clear when a security is represented indirectly. A third-party contractual token linked to a listed share may promise an amount based on dividends, but it does not necessarily give the holder the same rights as a direct shareholder. The holder's claim may be against a different issuer or vehicle. The SEC staff's January 2026 statement distinguishes models of securities tokenisation that matter to such arrangements.

## The voting problem

A vote provides a different example. The ability to trade a token does not automatically establish the right to vote, the process for communicating instructions or how votes are counted. The parties may have a custodian, a registrar and one or more intermediaries. The deadline for an intermediary to accept an instruction can be earlier than the issuer's final deadline.

A design that presents a vote button without tracing these responsibilities risks giving holders an impression of authority they do not possess. The relevant evidence includes who can exercise voting rights, how instructions are accepted, whether pass-through is provided, and how a holder knows whether the instruction reached the party entitled to act.

An accessible description of those arrangements could be valuable for tokenisation platforms, fund distributors and investors. It can also reduce the need for an investor to infer rights from the token's name or price.

## Reorganisations and non-standard outcomes

Not all corporate actions are payments of a fixed amount. A merger, rights offering or exchange might involve multiple alternatives, an election deadline or a new class of security. Fractional entitlements, tax documents and cash in lieu may need special treatment. A process designed around ordinary cash dividends may fail to represent those cases.

A useful first product therefore should not claim comprehensive corporate actions processing. It could concentrate on comparing source announcements, verifying the fields needed for a particular ordinary cash dividend and generating a structured review. More complex cases can be added only with actual institutional partners who can explain their responsibilities and supply properly authorised examples.

The output should make clear where an item is missing or ambiguous. Automated extraction of a notice can save time, but a model may infer values that are not stated or draw from the wrong section of a document. Quotations and references make the result easier to examine; they are not proof that the interpretation is correct.

## Where institutions will pay

The prospective commercial customers are not limited to exchanges. Registrars, custodians, fund administrators and operations teams already devote resources to interpreting announcements and coordinating outcomes. They may pay for a review tool that reduces repetitive checking and surfaces discrepancies before a payment or an instruction is prepared.

A sensible comparison uses real workflow metrics: time to prepare an event review, number of inconsistencies detected, the rate of false flags, and the effort required to resolve exceptions. An attractive interface is useful, but the commercial value lies in reliably improving the work. A specialist platform should demonstrate interoperability with the systems that already own the relevant records rather than pretending to replace them.

The strongest countercase is that entrenched vendors provide established messaging, data and processing services. A new tool must target a constrained gap, such as review of discrepancies across heterogeneous notices, before promising full event administration.

## Information quality and the human reviewer

When source documents differ, the first task is to identify whether they describe the same security and the same event. Similar issuer names may refer to affiliated entities. A security may have multiple classes with different rights. The same issuer may announce several events close together. An automated comparison that matches phrases but misses those distinctions can generate plausible-looking discrepancies where none exists, or incorrectly merge different events.

A human reviewer needs a clear view of both source records. Rather than producing a confident summary without context, a document-analysis tool can display the extracted values alongside the actual passages from which they were drawn. A reviewer can then judge whether the quoted text supports the value and whether the sources are relevant. Where the source text is unclear, a missing field is more informative than an invented value.

