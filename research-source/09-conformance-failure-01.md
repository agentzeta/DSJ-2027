# Markets Need Better Failure Evidence

*How reproducible operational tests could make financial infrastructure easier to evaluate*

Digital Securities Journal — Research preview — December 2026

A financial infrastructure provider often demonstrates its product using a successful transaction. The supporting presentation shows how a business action moves through a sequence of systems and arrives at a desired outcome. This is useful, but an institutional buyer is also interested in what happens when things go wrong. A payment arrives twice, a securities record is missing, a notice is corrected or an organisation can no longer access a previously trusted source. The investor's interest in the system may depend more on the quality of the response to those events than on the speed of the successful case.

There is a commercial opportunity in making these behaviours easier to compare. It is not enough to add a list of tests to a product. The tests need meaningful cases, documented assumptions, an agreed expected result and a way to distinguish what was observed from what has merely been asserted.

## Why failure cases are valuable

Financial infrastructure connects systems with different responsibilities. A small difference between records can arise from a delayed message, an error in an input, inconsistent interpretation of a term or an actual failure to perform an obligation. The same visible symptom may have very different consequences.

Suppose a fictional fund reports 1,000 units outstanding, but an operational report lists 1,001. The additional unit may be a duplicated import, an unprocessed cancellation or a deliberate change not yet communicated to the reviewer. A system should not conceal the difference by automatically choosing whichever number is more convenient. A sound operational process establishes what the discrepancy represents and who is responsible for resolving it.

An example of this kind is useful for evaluation because it can be reproduced. The relevant inputs can be specified, the expected observation can be agreed and competing systems can process the same case. That does not prove how a system will behave in an unknown future situation, but it provides a concrete comparison.

## The evidence problem in benchmarking

A benchmark can be misleading even when its individual tests are technically correct. A vendor might optimise its system for a set of tests known in advance while leaving other important risks unexamined. An easy test suite might have a high pass rate, but that says little about the product's performance against genuinely difficult or unfamiliar cases.

A useful institutional evaluation distinguishes public examples from held-out cases. It also records the version of the software, the assumptions about external systems and the conditions under which a result was obtained. Negative examples are important because a system that refuses every request may appear safe while being operationally useless.

The evaluation should examine both sensitivity and unnecessary interruption. Does the system detect a harmful discrepancy? Does it preserve a viable process when the inputs are correct? Does it report insufficient evidence rather than presenting a confident outcome? These questions have different meanings and should be measured separately.

The BIS and CPMI's 2024 review of tokenisation emphasises that familiar financial infrastructure risks remain important and can manifest in new ways. That is a useful starting point for designing operational tests: begin with the actual obligation and failure mode, then consider how new technology changes the problem.

## Synthetic examples and institutional cases

Synthetic test data are relatively easy to produce and share. They allow controlled variations without exposing confidential records. They are particularly valuable when developers need to examine a precise boundary, such as importing the same reference more than once or applying an outdated notice.

Institutional experiences offer a different kind of value. Real exceptions may involve unexpected combinations of dependencies, incomplete records, competing interpretations and business constraints. Such records can show where the theoretical workflow fails to describe actual practice. They may also contain commercially sensitive or personal information.

Collecting examples requires a lawful and ethical framework. The institution should control which material it releases and for what purpose. Identifiers and sensitive details should be removed or minimised as appropriate. Agreements should specify whether information can be used for evaluation, shared with other organisations, retained or re-used. The fact that a record is useful does not itself grant permission to use it.

The two types of data should not be combined in a way that makes synthetic examples appear to be actual institutional incidents. Reports should disclose their provenance and limits. The initial commercial value might be in independently reviewed synthetic cases while arrangements for permissioned institutional examples are developed.

## Independent judgement and disagreement

An observed exception needs a label that describes what should be considered correct under the defined conditions. In some cases that is straightforward arithmetic; in others it requires interpretation of institutional rules or legal documents. A benchmark author should not pretend every disagreement has an obvious answer.

Independent reviewers may reach different conclusions because the case is ambiguous or the governing assumptions are incomplete. That disagreement is useful information. A mature evaluation process records the reason for the difference, obtains the information necessary to clarify it or declares the case indeterminate. Forcing every case into a simple binary category can make a benchmark appear more precise than it is.

Reviewers should disclose conflicts and the scope of their expertise. A test set reviewed by the same people who built the software is useful during development but does not constitute independent assurance. Similarly, an external review of a limited example does not certify the entire system.

## From a detected discrepancy to a resolved case

A system that identifies an exception has performed only part of the job. The institution must determine who owns the resolution, what information is required and whether later actions have corrected the underlying failure. The historical record of the investigation can be useful when similar cases occur again.

Operational performance can be measured in ways that matter to a buyer: elapsed time to identify a discrepancy, time to assign it, time to reach an agreed resolution, number of unresolved cases, recurrence and the burden of false flags. A provider can compare these metrics before and after a carefully scoped implementation.

This also creates a reason for an institution to keep using the infrastructure if the system records useful context and improves coordination. But commercial switching costs should be earned by genuine operational value, not by making the customer's records inaccessible. Data portability and clear responsibility are essential.

## A market opportunity, with limits

A first service could be a reproducible review of a narrow workflow: fund dealing, a closing or reconciliation of a corporate-action announcement. It could include a catalogue of synthetic cases and a separate exercise on permitted historical examples. The buyer receives the test report, the unresolved questions and a way to rerun the same evaluation.

Established testing, audit and operational-risk firms already perform related work. A new provider must show that its focus on the intersection of conventional and tokenised records is useful. It must avoid claims that passing a benchmark establishes compliance, suitability, legal finality or universal security.

There are also legitimate limits to publication. Sensitive incident descriptions, customer information and security details should not be made public without appropriate clearance. Industry research can describe general failure categories and methodology without exposing proprietary infrastructure or individual incidents.

## A practical catalogue of operational scenarios

