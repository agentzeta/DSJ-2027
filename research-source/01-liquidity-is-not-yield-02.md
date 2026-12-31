Managers should therefore report concentrations by issuer, settlement asset, venue, legal wrapper, oracle and liquidity dependency as well as by company or sector. They should distinguish positions currently generating fees from positions outside their economic operating ranges, and disclose how much of the portfolio is accessible in cash without a forced unwind.

These are not uniquely blockchain considerations. Conventional funds have long struggled with valuation, liquidity mismatch and concentrated service providers. Programmability changes the possible speed of actions and the ability to inspect them, but not the obligation to understand the risks.

## The three prices of a tokenised stock

A tokenised share may have at least three relevant economic values: the reference value derived from its underlying equity, the current price available on a crypto-native trading venue, and the amount that can be realised through the applicable redemption or exit process. They can coincide. They need not.

Base's developer documentation illustrates why the distinction matters. Its integration guide separates market prices observed on onchain or offchain venues from reference pricing and notes that Coinbase Tokenized Stocks are limited to eligible users and jurisdictions [2]. It also describes adjustments to token multipliers for corporate actions. A risk system that treats the observed token quantity and the reference share price as interchangeable without accounting for the multiplier could misunderstand the scale of the exposure.

When the primary equity market is closed, a live token price may reflect new information, speculative positioning or a temporary imbalance in liquidity. A last-traded underlying price may, by contrast, be stale. Neither observation alone describes the price at which a substantial portfolio can be unwound. A thin market can produce a striking displayed price without offering much executable depth.

This is not an argument that trading outside established market hours has no value. An open venue may enable investors to respond to information, transfer assets or arrange collateral. It is an argument that increasing the hours of a trading interface does not automatically increase the hours of meaningful arbitrage, lawful redemption, reliable valuation or final settlement. These functions require different supporting institutions and may observe different calendars.

The portfolio investor needs to know which price is used to calculate share value, whether it is the same price used for subscriptions and redemptions, and how discrepancies are treated. A fair-value procedure during market closure should be specified before a shock, not improvised after a queue of redemption requests arrives.

## Why net asset value is not a liquidity promise

Imagine a portfolio with $1 million of reported net assets. Suppose $100,000 is cash, $900,000 is a collection of marked liquidity positions, and investors simultaneously request redemptions equivalent to $200,000. The portfolio may look comfortably solvent while unable to satisfy all requests immediately from cash.

An orderly unwind may require several transactions, market depth and actual eligibility to exchange or redeem its underlying assets. Converting positions under stress can produce a lower amount than the reported valuation and impose costs on remaining investors. It may be possible to meet redemptions through reserves or in-kind distributions, or to process them on a later date; each approach distributes costs and risks differently. Paying the first requesting investor the full calculated price without a fair procedure can disadvantage those who remain.

The problem is not solved by placing a vault interface around the portfolio. ERC-4626 standardises an interface for vaults with one underlying asset [3]. ERC-7540 extends this approach to asynchronous request and claim workflows [4]. Such standards can make compatible software easier to integrate, and the asynchronous design acknowledges that a request and its fulfilment may be separated by time. They do not, by themselves, determine eligibility, fair value, lawful suspension terms or the timing and solvency of a particular fund.

The issue is governance. An investor should understand the dealing timetable, valuation method, liquidity reserve, treatment of extraordinary costs, how competing redemption requests are handled and the conditions under which processing can be delayed. An investor who receives a fungible representation of a portfolio interest also needs to understand whether that representation is freely transferable and which process determines who is entitled to redeem it.

The appropriate solution may not be the same for a professional liquidity vehicle, a retail product and a corporate treasury. A compelling user experience should make those differences visible rather than imply that all kinds of holdings are interchangeable.

## What a meaningful performance report looks like

A serious publication of liquidity-portfolio performance ought to reconcile at least five separate quantities: capital subscriptions and withdrawals, realised fees and other income, realised losses and operating costs, unrealised changes in asset value, and distributions to investors or expenditure charged against the portfolio. Each quantity has a different economic significance.

Reported total return should include changes in net assets and distributions, adjusted for external capital flows. Gross collected fees should appear independently from fees earned but not yet realised. Where valuations are uncertain, the report should state the source and observation time rather than quietly combine incompatible snapshots. A cash-flow statement should indicate which income can actually be spent after other obligations.

For illustration, a portfolio starting with $100,000 in capital might collect $3,000 in trading fees while incurring $1,000 in execution expenses and suffering a $7,000 net adverse valuation move. Its economic performance is negative $5,000 before any other changes, despite the attractive gross fee counter. If it distributes the net $2,000 income, it also reduces the assets remaining to invest. Whether that distribution is permitted or economically sensible depends on the governing documents and risk conditions. This is illustrative arithmetic, not a model of a named product.

An independent assessment should also include an alternative scenario: what would have happened had the same starting inventory simply been held? Only then can the reader distinguish a manager's liquidity decisions from the market's movements. Survivorship bias is a concern if the data set includes only pools still active at the end of a study; the costs of failed or abandoned strategies belong in the comparison.

The burden of proof increases with the ambition of the product. A historical demonstration can illustrate the mechanism. A launch marketing claim requires much stronger evidence. A portfolio presented as appropriate for a particular investor class would require the applicable professional and legal assessments. These are different standards.

## The legal instrument survives the technological wrapper

The SEC's January 2026 staff statement distinguishes issuer-sponsored tokenised securities from third-party models, including custodial and synthetic arrangements [5]. The rights attached to these arrangements can differ materially. The investor may face exposure to a third-party intermediary that would not arise in the same way from holding the security directly. This observation is particularly relevant to a vehicle holding liquidity positions over such instruments: there may be several layers between the portfolio investor and the underlying operating company.

The legal analysis cannot be inferred from the token standard, the chain or the presence of a recognised company's ticker. Depending on the jurisdiction and structure, a pooled product, derivative, trading arrangement or managed strategy may raise different regulatory questions. Relevant professional advice is essential before offering or operating a real product. An interface can implement eligibility rules; it cannot prove that the rules themselves correctly capture every applicable legal requirement.

