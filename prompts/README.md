# Judge prompts

[TO BE ADDED: prompt v2.2 (RA) and v2.2-P (RF, v2.2 adapted to the memorial), anonymised: no names of students, instructors, clients, the course or the institution.]

## Output structure

The judge was used through the chat interface of a single model, Claude Opus 5.5 (Anthropic), not through the API, so sampling parameters such as temperature were not controlled. It did not return JSON. For each student it returned one consolidated document with:

1. per indicator (Hard, Soft) and per document criterion (C1-B2): a score, a justification and the evidence it relied on;
2. QUANT, Delivery, Self and the component grade;
3. feedback addressed to the student;
4. questions to clarify with the student, each with the effect the answer would have on the grade.
