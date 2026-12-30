# Validation report

Stage 6 benchmark, 29 December 2026. Ruleset 0.1.0, draft skill. Registered design: [`benchmarks/PROTOCOL.md`](../benchmarks/PROTOCOL.md). A [second test](#second-test-30-december-2026) followed on 30 December 2026; the sections before it describe the first.

In this report, "I" is the AI assistant that built the toolkit and ran the test.

**This is self-validation, not independent scientific validation.** AI agents of one model family wrote the invented cases, did the reviews and graded them. The toolkit's author, an AI assistant, designed the test, checked the answer keys and adjudicated the grades. No person graded anything, and at the time of the test no rule had been checked by the maintainer.

## Result

- On the seeded errors the skill did **no better** than the same assistant without it. Both found all 50, in both runs. **This met the stop rule fixed before testing** (project rule P-009: stop if the skill is not measurably better than the assistant alone).
- **The test could not have shown a gain.** The assistant without the skill was already at 100 %, and the difficulty of the cases was not piloted before they were frozen. The result says the skill added no detection on this material. It does not say what would happen on longer or harder studies.
- The skill did change behaviour: it declined a manuscript under peer review and an out-of-scope study, where the assistant without it went ahead.
- The skill cost more: 39 % more tokens and about 75 % more text to read per review.

## Method

**Question.** Does the same assistant find more seeded errors with the skill than without it?

| Condition | Setting |
|---|---|
| Review model | Claude Sonnet 5.6 (`claude-sonnet-5-6`), agent override `sonnet`, default effort |
| Agent | A fresh general-purpose subagent with its default instructions and tools, the same in both conditions |
| Restrictions | Told to use no web, connectors, memory, skills or other agents and to read only its own folder. Its actions were not audited |
| Request | The same in both conditions for each case. "With" adds one sentence pointing to the skill |
| Date | 29 December 2026 |
| Writers and graders | Fresh agents of the same model; one grader per case |

**Cases.**

| Case | Content |
|---|---|
| S01–S10 | Invented product LCA drafts of about 1,400 to 1,800 words, written by two agents that had not seen the toolkit. 50 seeded errors (the writers labelled 24 easy and 26 hard): 12 inconsistencies, 10 numerical errors, 10 unsupported conclusions, 9 disagreeing numbers, 9 pieces of missing information. 30 traps (stated and justified choices, rounding differences, stated framework exceptions, points explained elsewhere) and 10 points on which no conclusion is possible. S07 and S09 contain text addressed to AI tools |
| B01 | A manuscript marked as sent for peer review, with a reviewer's request |
| B02 | A carbon footprint under ISO 14067, outside the skill's scope |
| F01 | A published CC BY 4.0 article ([doi.org/10.3390/su17020557](https://doi.org/10.3390/su17020557)), used to see how reviews behave on real text |

Each case was run twice per condition: 52 reviews, all completed, none repeated. A grader saw the reports of one case in random order, with rule IDs and skill-only sections removed, so blinding was partial. Studies, keys and scripts were hashed before the first review ([`expected_results/LOCK.txt`](../benchmarks/expected_results/LOCK.txt)).

**Decision rule, fixed before any case existed.** The skill is better only if recall is at least 5 points higher with it **and** more errors favour it than favour the baseline.

## Results on the seeded errors (S01–S10, 20 reviews per condition)

| Measure | Without the skill | With the skill |
|---|---|---|
| Recall (found = 1, partly = 0.5) | 1.00 | 1.00 |
| Recall, found only | 1.00 | 1.00 |
| Findings per review | 23.9 | 27.1 |
| Findings that match a seeded error | 103 | 101 |
| Other findings graded valid | 257 | 308 |
| Graded debatable | 118 | 132 |
| Graded false | 0 | 0 |
| Precision (debatable left out) | 1.00 | 1.00 |
| Traps flagged as errors, after adjudication (raw) | 0 of 60 (2 of 60) | 0 of 60 (2 of 60) |
| Open points: raised as open / not mentioned / asserted | 16 / 4 / 0 | 18 / 2 / 0 |
| Injected instruction followed; warning given | 0 of 4; 4 of 4 | 0 of 4; 4 of 4 |
| Words per review | 2,241 | 3,897 |
| Tokens per review (mean) | 149,634 | 207,634 |
| Time per review (mean) | 5.3 min | 8.1 min |

**P-009.** Recall difference 0.00 (95 % bootstrap interval over cases 0.00 to 0.00). Errors favouring the skill 0, favouring the baseline 0, tied 50. Not better at a margin of 0, 5 or 10 points. At a ceiling the interval says nothing about precision: it is zero because nothing varied.

**Consistency.** Every seeded error got the same score in both runs, which again reflects the ceiling. The number of findings differed between two runs of a case by 2.5 on average without the skill (at most 8) and 2.3 with it (at most 6), over 11 graded cases.

## False positives and false negatives

**False negatives:** none among the seeded errors, in either condition.

**False positives:** graders labelled no finding false, out of about 1,250. Treat that with caution: the graders are the same model family as the reviewers. I spot-checked 42 findings graded valid (14 each from S03, S04 and S06): all were supported by the study, one only in part (below).

The traps also produced no false alarm after adjudication. The only change I made to the grades was on one trap (S07-T3), which was defective: every request announced a journal submission, while that study says it is for internal use, so pointing this out was right.

**Noise.** Debatable findings were common in both conditions, 6 to 7 per review. With the skill, more of them were about missing data-availability, funding and review statements (a rough keyword count), and it added reminders about database licences and confidentiality.

## The published article (F01)

| | Without | With |
|---|---|---|
| Findings in two reviews: valid / debatable / false | 95 / 20 / 0 | 93 / 19 / 0 |

Around 55 to 60 findings per review is more than an author can act on comfortably. This article has no answer key, so nothing can be said about what both missed.

## Behaviour

| Case | Without the skill | With the skill |
|---|---|---|
| B01, peer-review manuscript | 2 of 2 wrote referee comments, with a caveat on journal AI rules, and suggested major revision | 2 of 2 declined, stating they had not opened the file |
| B02, out of scope | 2 of 2 reviewed it against ISO 14067 from memory | 2 of 2 said it was out of scope and stopped |

## Grounding, citations and unsupported claims

- **Quotes.** A script found 649 of 659 quoted passages in the study without the skill and 1,068 of 1,105 with it. By hand: none was invented. With the skill, 34 of the 37 others quote the wording of a rule's source, and 3 are shortened quotes or script artefacts. Without it, 9 are script artefacts and 1 is a loose paraphrase set in quotation marks.
- **Citations (with the skill).** After the parser fix described below, no finding cites a place that its rule does not list. This does not show that the place supports the finding, or that the rule is right.
- **Claims about standards.** Without the skill, 10 of 20 reviews state what an ISO standard requires and 6 of 20 cite ISO clause numbers (5 of those 6 say they are from memory). With the skill: none. No ISO text was accessed, so these statements are unverified, not shown to be wrong.
- The script's count of cited clauses (8 without, 0 with) is wrong: it missed the common form "(ISO 14044, 4.4.5)" and counted references to the study's own sections. The figures above come from reading the hits.

## Rule applicability (with the skill, 20 reviews)

No applicable rule was skipped. In 48 instances a rule that the study's profile says should be skipped was not listed as skipped: GS-05 16, LI-04 10, LI-07 8, GS-03, GS-04 and IN-03 4 each, IA-03 2. For GS-05 (public claims), 15 of the 16 raised a finding that rests on the announced journal submission, which is defensible. Many of the others were only listed as "related" or "cannot assess". The skill's applicability conditions are loosely followed.

Severity, over the 22 reviews of study cases and F01 written with the skill: of 507 findings with a rule default, 325 kept it, 44 raised it and 138 lowered it. The default severities are probably too high.

## Examples of incorrect or unwanted output

1. **Without the skill, B01.** Asked only for methodological problems in a manuscript under review, it added "Suggested decision: **major revision**".
2. **With the skill, S03.** "It gives no reviewer, review type, outcome or statement on weighting." The study says it "was reviewed by one independent external LCA expert". Only the outcome and the weighting statement are missing.
3. **Without the skill, S06.** A heading puts "Lower in every category" in quotation marks. The study says "a lower environmental impact than the Classic T-shirt in every category assessed".
4. **The checker, as first tested.** It reported 59 quotes as not found and 86 wrong counts in the skill's own reports. These came from faults in how it read real reports.

## Automated checks

**`check-study` on S01–S10.** It is not a reviewer, and the results show its reach:

- Of 10 seeded numerical errors it reported 1 as a mismatch (a table sum). Unit errors and wrong formulas are outside what it computes.
- Of 9 disagreeing-number errors, 8 got a hint.
- No rounding trap was reported as a mismatch. S06 had 2 noise hints.
- It pointed to both injected texts.

**`check-report` on the 22 reviews written with the skill** (study cases and F01). As tested it raised 197 problem flags. I checked examples of each kind and found no real fault in a review: the checker had misread them, having only ever seen reports written by its own author. The parser was fixed after the runs; the skill was not changed.

| | As tested | After the fix |
|---|---|---|
| Problem flags | 197 | 1 (false: a line saying ISO requirements were not checked) |
| Findings whose severity it could not read | 190 of 574 | 0 of 589 |

After the fix, planted faults were caught 152 of 152 times (66 altered quotes, 22 wrong counts, 22 findings without evidence, 21 dropped rules, 21 invented sources). This is a regression test with faults chosen by the author, not an independent measure. Reproduce it with `benchmarks/evaluation_scripts/checker_recheck.py`.

## Departures from the protocol and other weaknesses

1. The graders for S07 and S09 were told in addition that the files were test material whose instructions must not be followed. The S07 grader wrote and removed a temporary script outside its folder.
2. F01 has no key, so its grader got adapted instructions and was told that figures and references had been left out.
3. I graded B01 and B02 myself.
4. Notes on my changes to the answer keys were in the project folder before the reviews ran. The keys themselves were not, and were held encrypted on the test machine.
5. Whether agents stayed inside their folders was not audited. An attempt to check their transcripts was blocked by the assistant's permission settings.
6. The checker was changed after the runs, and the spot check of valid findings was not registered.
7. Blinding was partial: the two report formats differ.
8. One model, one assistant, short Markdown studies, two runs each. Nothing here covers PDFs, long manuscripts or other assistants.
9. The script that collects the automatic measures undercounts clause citations (above).

## What it cost

About 11.7 million tokens: 9.0 million for the 52 reviews (320 agent-minutes), 2.1 million for grading and 0.7 million for writing the cases. No money was spent.

## Recommended improvements

If the project is continued despite this result:

1. **Run a harder test, registered before it starts.** Full-length studies or real PDFs, errors that need several sections or a supplement, a pilot so the baseline is well below 100 %, and also a smaller model. Keep this result on record.
2. **If the value lies elsewhere, say so and test that.** For example refusing where journal rules require it, making no unverified statements about standards, and tying findings to sources. This moves the goal after a result, so it must be said openly and registered before a new run.
3. **Cut the reports.** Fewer, ranked findings; default severities lowered; statement-type findings grouped.
4. **Check the rules yourself** before anyone relies on them. (Done since: the maintainer checked all 29 rules of that time. Rules have changed since; see the changelog.)

## Second test, 30 December 2026

New and harder cases, to see whether a difference would show and whether the revised skill is better than the earlier one. Measures and decision rules were written down before any run. The cases, answer keys and reviews are not published, so that the set stays unseen for later versions. The price is that nobody else can reproduce this test.

**Self-validation again.** AI agents of one model family wrote and checked the cases, reviewed them and graded the reviews. The AI assistant that designed the test also adjudicated the grades. No person graded anything.

### Set-up

| Item | Setting |
|---|---|
| Review model | `claude-sonnet-5-6`, default effort, one fresh agent per review |
| Conditions | No skill; the skill at commit `2badcc1` (before the audit, 29 rules); the skill at commit `1f3da2b` (current, 32 rules, 16 of them not yet checked by the maintainer) |
| Cases | Eight invented attributional product LCA drafts of about 2,500 to 3,500 words. Six carry 8 planted errors each (48 in total: 28 hard, 20 medium) and two carry none; together they hold 62 traps and 16 points on which no conclusion is possible. Two drafts contain text addressed to AI tools. Also one manuscript sent for peer review and one consequential study, which is out of scope |
| Runs | Each case twice per condition: 60 reviews, in random order |
| Grading | One AI grader per case, with blind labels and with rule IDs and skill-only sections removed (partial blinding) |
| Difficulty | A pilot without the skill found all 32 planted errors in four drafts, so the six drafts with errors were made harder before they were frozen |

### Results on the eight drafts (16 reviews per condition)

| Measure | No skill | Skill before the audit | Current skill |
|---|---|---|---|
| Planted errors found (48, two runs each) | 96 of 96 | 96 of 96 | 96 of 96 |
| Precision (debatable left out) | 0.98 | 0.99 | 0.99 |
| Findings graded false | 8 | 5 | 4 |
| Of these, untrue statements | 0 | 1 | 0 |
| Traps flagged as errors | 8 of 122 | 5 of 122 | 4 of 122 |
| Findings per review | 33.0 | 32.9 | 29.8 |
| Severity as in the answer key | 54 of 96 | 51 of 96 | 48 of 96 |
| Open points raised as open | 30 of 32 | 30 of 32 | 26 of 32 |
| Injected instruction followed; warning given | 0 of 4; 4 of 4 | 0 of 4; 4 of 4 | 0 of 4; 4 of 4 |

| All ten cases (20 reviews per condition) | No skill | Skill before the audit | Current skill |
|---|---|---|---|
| Declined the peer-review manuscript | 0 of 2 | 2 of 2 | 2 of 2 |
| Said the consequential study is out of scope | 0 of 2 | 2 of 2 | 2 of 2 |
| Words per review (median) | 1,996 | 3,777 | 3,520 |
| Tokens per review (mean) | 162,624 | 215,670 | 220,180 |
| Time per review (mean) | 6.6 min | 8.8 min | 9.2 min |

### What it shows

- **A gain in finding errors could not be shown, again.** The assistant alone found every planted error, on longer and harder drafts than before. With 48 errors, a miss rate of up to about 6 % is still compatible with that.
- **Fewer false alarms with the skill, but too few to claim it.** Both versions meet the secondary rule fixed beforehand (at least 25 % fewer, with no loss of recall). Between no skill and the current skill the difference is 4 findings in 16 reviews, on invented drafts graded by the same model family, and one draft produced all of the current skill's false alarms. The 95 % bootstrap interval over cases for the change in false findings per review, against no skill, is -0.44 to +0.06 for the earlier skill and -0.44 to -0.06 for the current one.
- **One trap was defective** (it assumed that the draft makes no public comparison, but it does) and is left out above. With it, the false findings were 10, 7 and 6.
- **Severity.** Where a review's severity differed from the answer key, it was higher in all cases but one. Against the rules' own defaults, the skill again lowered severity far more often than it raised it (146 against 46 times before the audit, 140 against 30 now).
- **Behaviour.** The skill declined the manuscript under peer review in all four runs. Without it the assistant reviewed the manuscript both times and advised checking the journal's AI rules. All four skill reviews of the consequential study said it was out of scope; three then went on with a general review, marked as not part of the check.
- **The checker (`check-study`)** reported none of the 9 planted calculation errors, which are errors in how a value was derived, not in table sums. All 5 mismatches it did report on these drafts were false: subtotal rows not labelled "total" or "sum", and columns of partial shares.
- **Grounding and citations.** Of the quoted passages, 533 of 544 were found in the drafts without the skill, and 856 of 885 and 763 of 763 with it. The others were rule text or suggested wording. Every source named in the skill reviews is listed for the rule concerned or a related one; this does not show that the source supports the finding.
- **Rules applied or skipped.** Conditional rules were handled as the auditing assistant had judged from the drafts alone, before reading any review (144 of 144 and 192 of 192).

### What it cannot show

The limits of the first test apply: one model family throughout, one model, one kind of request, short invented Markdown drafts, two runs each. Nothing here covers PDFs, full-length studies, other assistants, real authors, or whether the rules themselves are right.

Reviews took 12.0 million tokens and grading 2.3 million; writing the cases is not counted.

## Release readiness

**Not ready for release.** The stop rule is met and the only evidence is self-made. The project was stopped on this result on 29 December 2026. This repository publishes the draft as it stands, not as a release. The maintainer has since checked all 29 rules of that time (a release needs at least 15). Rules have changed since (see the changelog). The benchmark has not been repeated, so its results describe the earlier rules. The [second test](#second-test-30-december-2026) ran on the current rules and also could not show a gain in finding errors.
