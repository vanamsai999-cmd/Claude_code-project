# Mock exam papers

No real past papers were available (none in the repo, the uploads or Google Drive), so these are
**practice papers written from the official lecture notes**. Every numerical answer is checked by computer;
proofs follow the notes' own arguments. If you get real past papers from Moodle, add them to the module's
`originals/` folder and use them in place of these.

Plan (26–31 Dec, 5 study days with Sat 26 or Sun 27 off): Mocks 1–3 for each module, 9 papers in all, two a day (one on the last day). See `fsds-course/SCHEDULE_26-31_Dec_2026.md`.
Each paper also has a PDF with the same name.
Sit each paper in 2 hours under exam conditions, then mark it against the solutions.

| Mock | MATH6310 Metric Spaces & Topology | MATH6321 Cryptography | MATH6342 Linear Systems |
|---|---|---|---|
| 1 | [paper](MATH6310-mock-1.md) · [solutions](MATH6310-mock-1-solutions.md) | [paper](MATH6321-mock-1.md) · [solutions](MATH6321-mock-1-solutions.md) | [paper](MATH6342-mock-1.md) · [solutions](MATH6342-mock-1-solutions.md) |
| 2 | [paper](MATH6310-mock-2.md) · [solutions](MATH6310-mock-2-solutions.md) | [paper](MATH6321-mock-2.md) · [solutions](MATH6321-mock-2-solutions.md) | [paper](MATH6342-mock-2.md) · [solutions](MATH6342-mock-2-solutions.md) |
| 3 | [paper](MATH6310-mock-3.md) · [solutions](MATH6310-mock-3-solutions.md) | [paper](MATH6321-mock-3.md) · [solutions](MATH6321-mock-3-solutions.md) | [paper](MATH6342-mock-3.md) · [solutions](MATH6342-mock-3-solutions.md) |
| 4 | to write | to write | to write |
| 5 | to write | to write | to write |
| 6 | to write | to write | to write |

## Format used
- **MATH6321:** the official format from *MATH6321 Exam Information.pdf*: 2 hours, 5 questions
  (Ch 1 | Ch 2–3 | Ch 4 | Ch 5–6 | Ch 7), mostly computational, proofs not examinable.
- **MATH6310, MATH6342:** no official format found, so 2 hours and 4 questions × 25 marks, covering the whole syllabus.

## Things found in the lecture notes while writing these
- **MATH6321, Example 3.17(3):** for the LFSR with taps (1,0,1,0) the notes give periods 2 and 4 for the fills
  (0,1,0,1) and (0,0,1,1). Running the update rule $a_{i+4} = a_i \oplus a_{i+2}$ gives period 6 for both
  (other fills give 3 or 6). The notes' point still stands; only the numbers look wrong. Worth asking the lecturer.
