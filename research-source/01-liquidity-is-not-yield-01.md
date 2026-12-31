# Liquidity Is Not Yield

*Why a portfolio of tokenised-stock liquidity positions is a different financial proposition from a portfolio of stocks*

Digital Securities Journal | Research essay | December 2026

The most seductive claim in the emerging market for tokenised equities is that an investor can receive the economic exposure of a familiar share while earning the fees of an unfamiliar market. It sounds like a dividend with a technological upgrade. The proposed investor owns an interest in a pool through which other people trade an equity-linked token; each transaction generates revenue, and the investor participates in that revenue. Package several pools together and a diversified income product appears within reach.

That is a compelling description of a possibility, but not yet an investment proposition. Fee income is a payment for providing a service under particular market conditions. It is neither a contractual coupon nor an assurance that capital will survive. The liquidity provider bears a changing inventory, takes the other side of traders' demand, and may face an exit at precisely the moment its balance sheet is least able to accommodate one. The most interesting financial innovation is therefore not issuing another token. It is making the economic trade-off legible to people who might otherwise mistake a stream of gross receipts for sustainable earnings.

As tokenised securities move beyond demonstrations, three distinctions deserve particular attention: exposure to the underlying share versus exposure to the market making that share tradeable; accounting value versus the cash obtainable upon exit; and an investor's legal claim versus what a transfer on a blockchain appears to promise. These distinctions will matter to asset managers and regulators alike.

## A share and a liquidity position are different assets

A conventional equity portfolio owns a collection of shares, directly or through a structure giving the investor rights against an intermediary. Its value responds primarily to the prices, distributions and corporate actions of the underlying companies, alongside the costs and other risks of that structure. Selecting a diversified collection changes the distribution of exposures but not, in principle, the nature of the underlying economic proposition.

An automated-market-maker position is different. Consider a simple market comprising a stock-linked token and a dollar-denominated settlement token. A provider supplies the two assets and traders exchange one for the other. Depending on the market design, the pool's rules alter the relative inventory as trading occurs. An investor who entered with a particular quantity of shares and cash has, after a substantial price change, a different mixture of both.

When the share rises, the liquidity provider may have sold some of the appreciating asset into demand and accumulated the other asset. When the share falls, the position may accumulate more of the declining asset. Trading fees compensate the provider for performing this service, but they are not automatically sufficient to compensate for the inventory change. Uniswap's own liquidity-risk documentation expressly identifies divergence loss, volatility, out-of-range positions, contract vulnerabilities and management costs [1]. Pools with concentrated liquidity add a further dependency: a position outside its specified range may cease generating fees altogether.

This is why a broad stock index and a broad liquidity-position index cannot be substituted for one another simply because both display the same ticker symbols. Conventional sector weights describe underlying holdings at a point in time. A liquidity portfolio has dynamic exposure that depends on market rules, realised trading, liquidity concentration and the provider's decisions about rebalancing. A graph of a stock's past returns is not a graph of the returns of the corresponding liquidity strategy.

The difference is especially important in a market where familiar icons and company names can make a new exposure feel more familiar than it is.

## The mathematics beneath the fee counter

A deliberately simple example helps. Assume a full-range, constant-product pool with two assets, one worth a dollar and the other initially worth 100 dollars. An investor supplies equal values of both: 50 dollars of each, for a total of 100 dollars. Assume no fees, no other portfolio changes, frictionless arbitrage and a settlement token maintaining its dollar value.

If the second asset doubles in price, holding the original quantities separately would be worth 150 dollars. Under the constant-product model, the pool position is instead worth approximately 141.42 dollars. Its value has risen, but it has underperformed the passive holding by about 5.72 per cent. If the stock-linked asset halves, the passive holding is worth 75 dollars while the pool position is worth roughly 70.71 dollars, producing the same proportional divergence under these assumptions.

The formula for the relative value of a full-range, equal-value constant-product position, compared with holding the original quantities, is twice the square root of the relative price change divided by one plus that change. This is a mathematical illustration, not a forecast for a live market, and it omits fees and execution costs. It should not be applied unchanged to concentrated positions or other market-making curves. In a working venue, price paths, volume, range choices, fees, competition and adverse selection all matter.

What the example establishes is more elementary: a positive absolute return can coexist with a negative return relative to a plausible alternative. If the investor receives several dollars in fees during the doubling scenario, whether the liquidity strategy outperforms holding the assets depends on the value of those fees after costs and the inventory effect. An interface showing only the dollar amount of collected fees conceals the comparison.

Nor is a positive fee number enough to establish positive absolute performance. In a declining market the asset values may fall much faster than fees accumulate. A provider who pays for repeated rebalancing, transactions and custody may face additional deterioration. It is misleading to call every fee received a distributable economic profit.

The correct benchmark depends on the objective. An investor seeking equity beta might compare with an appropriate passive stock and cash allocation; a professional liquidity manager may compare with a feasible alternative market-making strategy; a treasury focused on funding expenses should compare against a diversified liquid reserve and the cost of forfeiting optionality. A single advertised yield cannot answer all three questions.

## Diversification does not make a liquidity business passive

Pooling interests in several stock markets offers apparent benefits. It can lower concentration in one company, spread operating costs and simplify exposure management. One investor may not want to manage positions in dozens of separate venues. A portfolio structure can offer a common accounting denominator and a coherent policy for the treatment of expenses, cash balances and redemptions.

It can also create concentrations that a stock-market classification misses. Ten pools could all depend on the same stablecoin, the same token issuer, the same oracle infrastructure, the same bridge or the same market-making venue. A portfolio containing large technology, healthcare and industrial companies can thus share a single operational point of failure. Even diverse underlyings can become correlated when investors seek cash at the same time.

Two risks are particularly easy to hide behind a diversification label. First, fees are determined by market activity and competitive liquidity. Adding a new pool to a basket does not necessarily add a reliable source of net income; its trading activity may be low, its fees expensive to harvest or its range inappropriate for the observed market. Second, selling or redeeming a portfolio interest is a different task from valuing its constituent assets. Ten marked positions do not imply ten available exits at their marked prices.

