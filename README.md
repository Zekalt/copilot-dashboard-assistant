# Copilot dashboard assistant

A free Microsoft 365 Copilot Chat agent that explains two Power BI dashboards to staff: what a number means, where it comes from, how it is calculated and which page and filter to use. It answers only from a data dictionary written into its instructions, and it says so when something is not documented.

*I built this in 2026 as a data analyst at a higher-education provider, for the [academic dashboard](https://github.com/Zekalt/power-bi-academic-performance) and the [student dashboard](https://github.com/Zekalt/power-bi-student-analytics). The instruction files here are the ones I used, with the institution, people, contact details and dated figures removed.*

## Why it was needed

The dashboards had grown to 9 and 11 pages, and most questions I got were the same: what does Slipping mean, why do the grade rates not add up, is the pass rate all passes, which page shows a course in a given trimester. A Definition page existed, but people asked anyway. I wanted one place people could ask in plain language without me in the loop, and without anyone needing a paid licence.

## How it works

```mermaid
flowchart LR
    A[Power BI model] -->|measures, DAX, Power Query, Definition page| B[Data dictionary]
    B --> C[Agent instructions\nrules + dictionary, under 8,000 characters]
    C --> D[Copilot Chat agent]
    E[Staff question] --> D
    D --> F[Answer: direct answer, where, source, calculation, notes]
```

1. I pulled every measure, its DAX, the Power Query steps and the Definition page text out of the report file.
2. I rewrote that as a short dictionary per page: the definition in plain words, the calculation, the source and the caveats.
3. The dictionary sits inside the agent instructions together with a small set of rules.
4. Staff open the agent in Copilot Chat and ask in their own words. It answers in the language of the question.

## Decisions that mattered

**Explain, don't query.** The first plan was an agent that runs live DAX against the model. That needs a paid Copilot Studio set-up, model permissions and a privacy review for student-level data. What people actually asked was "what does this mean", not "what is the number". An explainer over a dictionary has no student data in it, costs nothing and took days, not months, to build.

**Instructions only, no knowledge files.** The free agent builder can read uploaded files, but I could not confirm that colleagues without a Copilot licence would be able to use an agent with attached knowledge at no cost. So the whole dictionary lives in the instructions field. That is where the 8,000-character limit comes from, and why the dictionary is terse. `tools/check_instructions.py` checks the limit.

**One agent per dashboard, not one split agent.** The academic dictionary alone nearly fills the limit. Splitting one dashboard across two agents would make users guess which one to ask, so each dashboard has its own agent.

**Refuse, don't guess.** The rules forbid example figures, typical values and general web knowledge for local terms. When a term is missing, the agent gives one fixed sentence and stops. A wrong definition from the agent looks like an official one, so a fixed refusal is safer than a guess.

**Fixed answer format.** Every answer has the same parts: direct answer; Where (Page > Visual); Source; Calculation; Notes. People learn where to look, and it is easy to check an answer against the dashboard.

## What is in the repo

- `agent/instructions_academic_dashboard.txt`: rules and dictionary for the 9-page academic dashboard (enrolment, grade, survey, attendance, risk, engagement, assessment, EFTSL)
- `agent/instructions_student_dashboard.txt`: the same for the student dashboard (offers, CoE, agents, intake, demographics, conversion, attrition)
- `tests/question_bank.md`: the questions I tested with, what a correct answer must contain, and what testing changed
- `tools/check_instructions.py`: checks each file against the character limit, the required rules and stray e-mail addresses

## Run the check

```
python tools/check_instructions.py
```

It prints the character count for each instruction file and fails if a file is over 8,000 characters, misses one of the core rules or contains an e-mail address other than the placeholder.

## Set it up yourself

1. In Microsoft 365 Copilot Chat, create an agent and skip straight to the configuration form.
2. Paste one instruction file into Instructions. Leave web search off.
3. Add three or four starter prompts from the question bank.
4. Test in the preview pane only, with every question in the bank, then share the link with the dashboard's viewers.
5. When a measure changes, update the dictionary, run the check and paste the whole file again.
