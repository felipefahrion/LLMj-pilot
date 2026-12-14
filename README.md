# Supplementary material: Multi-evidence competency assessment with an LLM-as-a-judge in a project-based SE course

Supplementary material for the paper "Towards Multi-Evidence Competency Assessment in Software Engineering Education: An Experience Report on LLM-as-a-Judge" (under review). This version is anonymised for double-blind review.

## Context in one paragraph

In a project-based software engineering course, an LLM judge scored each student against a weighted rubric while cross-checking sprint reports, a progress report (RA), a final report with a memorial (RF), the commit history of the team's repositories, a task board (Class 1 only) and two rounds of a 360 peer assessment. Two classes ran in parallel in the same semester, with different instructors and client projects (Class 1: 17 students, judge used during the semester; Class 2: 15 students, judge run after the semester for comparison only). The judge's grades were compared with the instructors' grades.

## Contents

| Path | What it is |
|---|---|
| `supplement.tex` | LaTeX source of the supplementary document: rubric, judge setup, all data tables, agreement results, feedback excerpts and reproduction steps. |
| `rubric/rubric.md` | Full rubric: grade formula, Hard and Soft indicators, anchoring at 8, verifiable-evidence rule, QUANT and the 13 document criteria with weights. |
| `prompts/` | Full judge prompts in Portuguese (`prompts_pt-br.tex`: v1, v2.1 and v2.2 for the RA) and the structure of the judge's output. |
| `feedback/feedback_excerpts.md` | 15 translated excerpts of the judge's feedback and the questions it generated for one-on-one meetings. |
| `data/grades.csv` | RA and RF grades from the judge and the instructor, per student. |
| `data/llm_components.csv` | The judge's components per student and report: Hard, Soft, QUANT, document grade, Delivery, Self and grade. |
| `data/llm_document_criteria.csv` | The judge's scores on the 13 document criteria (RA and memorial). |
| `scripts/` | Analysis scripts (Python). |
| `results/` | Outputs of the scripts, as reported in the paper. |

## Data dictionary

`grades.csv`: `class` (T1 = Class 1, T2 = Class 2); `student` (code, see below); `level` (I-IV; level IV students have a management role; NA where showing it would identify the student); `llm_ra`, `llm_rf` (judge's RA and RF grades, 0-10); `prof_ra`, `prof_rf` (instructor's grades); `note`:
- `memorial_resubmitted`: the student sent a new version of the memorial; the judge's RF grade uses the new version, and there are signs that the instructor graded the earlier one;
- `no_artifacts_excluded`: delivered nothing; excluded from all statistics;
- `dropped_out_mid_semester_excluded`: dropped out mid-semester after delivering the reports; the instructor gave 0; excluded from the agreement statistics.

In Class 2, the instructor's official grade for level IV students also includes a panel grade that the judge did not assess; `prof_ra` and `prof_rf` exclude it.

`llm_components.csv`: `part` (RA or RF); `hard`, `soft` (0-10); `quant` (0-10); `document` (RA or memorial grade, 0-10); `delivery` = quant x document / 10; `self` (self-assessment in the 360, 0 if absent); `grade`. Hard is shown rounded to one decimal place when gaps are not applicable (e.g. 8.75 as 8.8); the grade uses the exact value. Class 1 RA components are not included [TO BE ADDED].

`llm_document_criteria.csv`: `document` (RA or memorial); `C1`-`B2` (0, 1 or 2; see `rubric/rubric.md`); `grade`. Blank criteria: the criteria of the resubmitted memorial were not recorded (Class 1, E12 and E13). Class 1 RA criteria are not included [TO BE ADDED].

## Anonymisation

- Students are coded E1, E2, ... in random order within each class; E1 in Class 1 and E1 in Class 2 are different students. The key between codes and names is not published.
- The material contains no names of students, instructors, clients, the course or the institution. Students' own texts, the evidence passages and individual feedback documents are not published, because they could identify students; the excerpts in `feedback/` are short, translated and stripped of names.

## Reproducing the results

Python 3.13 with the packages in `requirements.txt`:

    pip install -r requirements.txt
    python scripts/calibration.py data/grades.csv results/calibration_results.csv
    python scripts/calibration_checks.py data/grades.csv > results/calibration_checks.txt
    python scripts/divergences.py data/grades.csv > results/divergences.txt   # also writes data/divergences.csv
    python scripts/scatter.py data/grades.csv results/g1_scatter.pdf
    python scripts/scatter_tex.py data/grades.csv results/g1_scatter.tex
    python scripts/check_rubric.py data

Agreement measures (Section 6 of the paper): mean absolute error, bias (mean of judge minus instructor), Spearman and Pearson correlations and the share of students within 0.5 points. 95% confidence intervals use the percentile bootstrap (10,000 resamples, seed 2027) for means and correlations, and the Wilson interval for proportions. G1 = 0.25 x RA + 0.75 x RF for both graders. Exclusions: Class 1 E10 and Class 2 E1 (see `note`).

## License

[TO BE CONFIRMED] Data, rubric and texts: CC BY 4.0. Code: MIT.

## How to cite

[Citation and DOI to be added after review.]
