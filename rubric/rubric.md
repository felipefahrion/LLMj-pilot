# Assessment rubric used by the LLM judge

This is the rubric given to the judge in both classes (prompt v2.2 for the progress report, RA; v2.2-P for the final report, RF). Translated from Portuguese.

## 1. Grade formula

Both graded components (RA and RF) use the same formula:

    Grade = 0.40 x Hard + 0.40 x Soft + 0.15 x Delivery + 0.05 x Self

The semester grade combines the two components as G1 = 0.25 x RA + 0.75 x RF. The RA covers sprints S0 and S1; the RF covers S2 to S4 and the final memorial.

| Component | Range | Definition |
|---|---|---|
| Hard | 0-10 | scope [0-3] + delivery rate [0-3] + justification of gaps [0-2] + next steps [0-2]. When the student completed everything and the sources confirm it, gaps are not applicable and Hard = (scope + delivery rate + next steps) x 10/8. |
| Soft | 0-10 | specificity of the problem reported [0-4] + depth of the lesson learned [0-4] + ownership [0-2]. |
| Delivery | 0-10 | QUANT x (document grade / 10). The document is the RA in the first component and the memorial in the second. |
| Self | 0-10 | the grade the student gave themselves in the 360 peer assessment (0 if the student did not answer). |

## 2. Anchoring at 8

- Without contrary evidence, indicators stay at their default: scope 2.5, delivery rate 2.5, gaps 1.5 and next steps 1.5 (Hard = 8); problem 3, lesson 3 and ownership 2 (Soft = 8).
- A score of 9-10 requires evidence of a highlight. 6-7 requires evidence of a specific problem. 5 or less requires evidence of a serious problem.
- Shallow writing does not lower Hard or Soft. Lack of detail is scored only in document criteria C3 and C4.

## 3. Verifiable-evidence rule

A score only goes down on a verifiable source (the commit history, the task board, a missing delivery, or a contradiction in the student's own text) or on the student's own admission. A teammate's claim in the 360 assessment that no other source confirms does not lower a score; the judge turns it into a question for the student instead.

In Class 2 there was no task board, so the management work of level IV students had no verifiable source and never lowered a score.

## 4. QUANT (quantity of deliveries)

- RA: 10 when the S0 and S1 sprint reports and the RA were delivered. Each missing sprint report subtracts 1 point (9 or 8). Without the RA, QUANT is 2, 1 or 0, depending on the sprint reports delivered.
- RF: starts at 10 and loses 1 point for each missing S2, S3 or S4 sprint report. A late report counts as delivered.

## 5. Document criteria (RA and memorial)

Each criterion scores 0, 1 or 2. The document grade is the sum over criteria of (weight x points / 2), divided by 10 and rounded to one decimal place. If C3 or F1 scores 0, the document grade is capped at 6.0. In the RA, the conclusion (C5) scores 2 for everyone, because the document is still in progress; in the memorial, C5 is assessed. Only the chapter about the class project is assessed.

| Block | Criterion | Weight |
|---|---|---|
| Content | C1 Context and participants | 5 |
| | C2 Process and technologies | 8 |
| | C3 Individual activities | 12 |
| | C4 Difficulties and lessons | 10 |
| | C5 Conclusion | 5 |
| Figures and tables | F1 Mandatory artifacts (database, architecture, screens) | 12 |
| | F2 Figure-text integration | 8 |
| Presentation | A1 Language | 8 |
| | A2 Visual formatting | 6 |
| | A3 Captions and lists | 6 |
| | A4 Acronyms and abbreviations | 5 |
| Bibliography | B1 Citation style (ABNT) and ordering | 8 |
| | B2 Correspondence between text and reference list | 7 |

The weights sum to 100, so a document with every criterion at 2 scores 10.0.

`scripts/check_rubric.py` recomputes every document grade, Delivery value and component grade in `data/` from this rubric.
