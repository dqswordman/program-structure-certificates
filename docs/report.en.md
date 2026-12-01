# Certifying when a second replacement rule is required

Wenzhang Du · arXiv:2611.24975v1 · v1.0.2 · 2026-12-01

Change the sixth demonstration while keeping the same two-rule reference program. A finite search checks that every legal one-rule alternative fails. With five shared examples across 120 families, Qwen3-8B completed 67 control tasks and 12 tasks requiring both rules, yet its success on a hidden distinguishing pair rose 9.17 percentage points.

## One changed example eliminates a shortcut

A task shows six input–output pairs. Five stay fixed. In the control, the sixth maps iiiexa to iiiazy. Replacing exa with azy fits all six, but so does a longer program that first replaces ex with azw and then wa with y. The displayed outputs alone allow either explanation.

In the matched separation task the final pair becomes wbawex → wbayzw. The shortcut leaves wbawex unchanged. The two-step program produces wbawazw after its first rule and wbayzw after its second. All other demonstrations stay fixed. The figure traces both explanations on this archived task.

![Worked example comparing the control and separation demonstrations and the one- and two-rule programs.](figures/construction.png)

Figure 1. Read the last demonstration under each program. Both programs fit the control, but only the two-step reference produces wbayzw on the changed input. Enumeration checks every legal single rule.

## A finite certificate for minimum length

Here a rule replaces every non-overlapping occurrence of a literal string. Rules run in sequence. The study fixes a finite alphabet, a left-hand side of one to three characters and a right-hand side of up to three. A changed output rules out the empty program. The verifier enumerates the legal one-rule explanations and executes a two-rule witness.

One legal single rule fits the control and none fits its partner. A changed output also excludes the empty program. Because the reference executes successfully in both tasks, these checks fix the minimum lengths at one and two. The verifier uses only the displayed pairs, before either model sees them. Its guarantee is relative to the specified replacement language and rule lengths.

## Displayed tasks and hidden distinguishing pairs

The control and separation tasks share their reference program and five examples in the comparison below. Only the sixth example changes. Success on all displayed pairs, on a hidden pair deliberately chosen to distinguish programs, and on new strings measures three different behaviors. Each difference pairs tasks from the same reference family.

Each of the 120 reference families supplies matched control and separation tasks with three to six shared examples, plus one arm-specific example. The panel contains 1,440 new trajectories and 480 previously saved base-five trajectories for Qwen3-8B and Olmo-3-7B-Think. The certified comparison uses 119 families at bases three and four and all 120 at bases five and six.

With five shared examples, Qwen satisfies all displayed pairs in 67 of 120 control tasks and 12 of their partners. Olmo’s counts are 52 and 15. Both models are more likely to pass a separate input–output pair omitted from both prompts. The table pairs tasks by reference family. Differences are in percentage points, with pointwise 95% intervals.

![With five shared examples, both models complete fewer displayed tasks and succeed more often on the hidden pair.](figures/paired-comparison.png)

Matched control and separation tasks from 120 families share five demonstrations. Points subtract control from separation. Lines are pointwise paired 95% intervals. The hidden pair was chosen to distinguish programs.

| Model | Displayed, control → separation | Displayed Δ (pp) | Hidden pair Δ (pp) |
| --- | --- | --- | --- |
| Qwen3-8B | 67 → 12 / 120 | −45.83 [−55.00, −36.67] | +9.17 [+4.17, +15.00] |
| Olmo-3-7B-Think | 52 → 15 / 120 | −30.83 [−40.83, −20.83] | +11.67 [+6.67, +17.50] |

Five shared demonstrations and one changed demonstration, with 120 matched families per model. Δ is separation minus control. Across all eight settings, displayed completion falls by 23.53–45.83 points while hidden-test success rises by 8.40–13.45 points.

## Behavior on new strings

The hidden pair was chosen to distinguish programs. A second evaluation draws 32 uniform strings and 32 strings that activate both reference rules for each family. Uniform-input agreement falls in every model and base-count setting. Of the 3,840 uniform inputs, 3,325 map to themselves under the reference.

On strings that activate both reference rules, programs returned for the separation task agree with the reference on only 1.93–5.78% of inputs across settings. With five shared examples, agreement is 2.76% for Qwen and 2.01% for Olmo. Passing one test chosen to expose a shortcut leaves substantial uncertainty about what the program does on other strings.

## An unchanged output can rule out a shorter program

In another family, the reference replaces f with fdd and then db with c. The displayed string iyxbdc stays unchanged. The candidate rule b → dc would return iyxdcdc, so this apparently uneventful example excludes it. Removing the example at the smaller demonstration counts restores a one-rule solution. The family was selected from this change in its certificate before examining model outcomes.

## Verify a certificate and replay the outcome tables

Extract the release, enter its top-level folder and run the first two commands with Python 3.11 or later. The third uses NumPy and writes to a new directory. It verifies 960 certificates, 7,680 reference labels and the saved programs, then compares the three reconstructed tables with their archived counterparts.

The 120-family experiment can be replayed from the released task specifications and saved trajectories. The result map separately lists the earlier discovery and timed-search studies. For the retrospective list of 1,008 tasks, the historical sampling and filtering steps remain unresolved, which limits what that list can establish about task frequencies.

```sh
python -B verify_manifest.py
python -B replay_fixture.py
python -B reproduce.py --out replay
```

## Sources

- [Paper and version history · arXiv](https://arxiv.org/abs/2611.24975)
- [Version 1 with appendix · HTML](https://arxiv.org/html/2611.24975v1)
- [Figure 1 executable fixture](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/fixtures/end_to_end.json)
- [Primary and witness effects](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)
- [Uniform and active input panel](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/BROADER_PANEL_READABLE.csv)
- [Identity-example certificate](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/worked_case.json)
- [Paper-to-artifact result map](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/docs/result-map.csv)
- [Interactive certificate explorer](https://huggingface.co/spaces/DQSWORDMAN/program-structure-certificates)
