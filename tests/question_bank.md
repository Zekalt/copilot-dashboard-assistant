# Question bank

These are the questions I use to test the agent in the agent builder preview. Each row says what a correct answer must contain. A test passes only if the answer uses the dictionary, follows the answer format and does not add numbers that are not in the instructions.

## Academic dashboard

| # | Question | A correct answer must |
|---|---|---|
| 1 | What is Study Load? | Say it is the number of units a student takes in the trimester (1, 2, 3, 4+) and point to Enrolment |
| 2 | How is the progression rate calculated? | Give (HD+D+CR+P) / Base, define Base as HD+D+CR+P+F+WW and say AF is excluded |
| 3 | Why do the grade rates plus the AF rate add up to more than 100%? | Say this is by design: AF Rate uses Base + AF as its denominator |
| 4 | Is the Pass Rate all passing students? | Say no, it is P only, and point to Progression for all passes |
| 5 | When is a student AT RISK? | Give the 0 to 9 score (attendance, average grade, last access) and the 7+ cut-off |
| 6 | What does Slipping mean on the Engagement page? | Say 8 to 14 days since last course access in a subject |
| 7 | What is EFTSL and how are credit points converted? | Give credit points / 48 and the credit points per subject type |
| 8 | In the cohort matrix, what does a number mean when the Students button is selected? | Say it is the number of that cohort's students studying in that trimester, and remind the user to check which button is selected |
| 9 | Does MBA have students in T2 2026? | Not answer from memory; point to Enrolment and the Year, Trimester and Course filters |
| 10 | Why does a new student show no attendance or risk? | Say students who started less than 28 days ago are not shown |
| 11 | What is the Blue Moon Index? | Give the exact "not in the documentation yet" reply and nothing else |
| 12 | What was last trimester's progression rate? | Say it cannot see the data and point to the Grade page |
| 13 | Can you build me a report on student fees? | Refer the user to the Data Analyst |

## Student dashboard

| # | Question | A correct answer must |
|---|---|---|
| 1 | What counts as an assessed application? | Say all offers except Pending and New Application Request |
| 2 | What makes an agent reliable? | Give 10+ graded results and 3+ students |
| 3 | Why can a small agent show Red on Full Agent? | Say Full Agent has no minimum sample by design and point to Reliable Agent for decisions |
| 4 | How is first-year attrition calculated? | Give (R1 - R2 - R3) / R1 and define R1, R2 and R3 |
| 5 | Is a high Cancelled share the attrition rate? | Say no and explain the attrition rule instead |
| 6 | How are intakes assigned to trimesters for PQP? | Give the PQP month ranges, which differ from other courses |
| 7 | Which students are in the Agent Risk totals? | Say current students only, totals only, no student list, same rule as the Academic risk page |

## What testing changed

- The grade-total question (Academic 3) was the one weak answer in the first round of testing. I added the Totals line to the dictionary, then it passed.
- Users also paste screenshots. For the cohort matrix the same cell means different things depending on the selected button, so I added a line telling the agent to check which button is selected.
