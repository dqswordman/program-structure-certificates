# One changed example can rule out every one-rule program

Wenzhang Du · v1.1.0 · 2026-12-01

[Download the report PDF](report.en.pdf)

A two-rule program can generate six examples that a single rule also fits. Exhausting the legal one-rule alternatives certifies when changing the sixth example makes two rules necessary. With five shared examples in 120 matched families, Qwen3-8B solved 67 control tasks and 12 certified two-rule tasks. Its success on a hidden distinguishing pair rose 9.17 percentage points, yet agreement with the reference on new strings activating both rules was only 2.76% in the two-rule condition. Those tests measure different kinds of success.

## Two explanations fit until the sixth example changes

RobustFill learns string transformations from examples. Here the question is what the examples logically require within a specified language. A model can match every displayed output with a shortcut whenever those outputs also admit a shorter program. Holding the reference program fixed while replacing one example changes that requirement in a way that can be proved before either model runs.

In the control task, replacing exa with azy explains all six demonstrations, including iiiexa → iiiazy. The two-rule reference also fits. Substitute wbawex → wbayzw for the last pair. Now the shortcut leaves the input unchanged, whereas the reference first produces wbawazw and then wbayzw. The first five demonstrations are identical.

![Worked example comparing the control and separation demonstrations and the one- and two-rule programs.](figures/construction.png)

Five examples and the reference program stay fixed. The replacement sixth example defeats the one-rule shortcut. Exhaustive testing of all legal single rules, together with the two-rule witness, establishes the new minimum.

[Source](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/fixtures/end_to_end.json)

## A lower bound from enumeration, an upper bound from execution

One rule replaces all non-overlapping occurrences of a literal string. The alphabet is finite, the left side has one to three characters and the right side has at most three. For each task the verifier enumerates every legal rule and tests it against all displayed pairs. Any changed output rules out the zero-rule identity.

The control has a surviving one-rule solution. Its partner has none, and the executable two-rule reference succeeds on both. Together these checks establish minimum lengths one and two. They say exactly what is identifiable about length in this language, even when several programs share that minimum.

## Displayed-task success falls while a hidden test improves

At five shared examples, each of 120 families contributes both tasks. Qwen3-8B finishes 67 control tasks and 12 two-rule tasks, a drop of 45.83 percentage points (paired 95% interval 36.67 to 55.00 points in magnitude). Olmo-3-7B-Think finishes 52 and 15, respectively. The programs are tested under the same definition of displayed success in each arm.

![With five shared examples, both models complete fewer displayed tasks and succeed more often on the hidden pair.](figures/paired-comparison.png)

Matched control and separation tasks from 120 families share five demonstrations. Points subtract control from separation. Lines are pointwise paired 95% intervals. The hidden pair was chosen to distinguish programs.

[Source](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)

The held-out test uses an input–output pair chosen to expose a program difference and omitted from both prompts. Its success rate rises by 9.17 points for Qwen (4.17 to 15.00) and 11.67 for Olmo (6.67 to 17.50). Pairing is by reference family. Both estimates have pointwise intervals. Across the wider three- to six-shared-example panel, 119 families pass certification at three and four, and 120 at five and six.

Five shared demonstrations and one changed demonstration, with 120 matched families per model. Δ is separation minus control. Across all eight settings, displayed completion falls by 23.53–45.83 points while hidden-test success rises by 8.40–13.45 points.

| Model | Displayed, control → separation | Displayed Δ (pp) | Hidden pair Δ (pp) |
| --- | --- | --- | --- |
| Qwen3-8B | 67 → 12 / 120 | −45.83 [−55.00, −36.67] | +9.17 [+4.17, +15.00] |
| Olmo-3-7B-Think | 52 → 15 / 120 | −30.83 [−40.83, −20.83] | +11.67 [+6.67, +17.50] |

[Source](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)

## Scope of the certificate on unseen strings

A deliberately distinguishing pair tests one behavior. A separate evaluation draws 32 uniform inputs and 32 inputs that activate both reference rules per family. With five shared examples, agreement on the second group is 2.76% for Qwen and 2.01% for Olmo in the two-rule condition. Across settings it ranges from 1.93% to 5.78%.

Of the 3,840 uniform inputs, 3,325 are unchanged by the reference, so input selection changes what agreement can reveal. The certificate concerns the shortest explanation of the displayed examples. Performance on new strings requires specifying the distribution of those strings.

## An unchanged output can eliminate a shortcut

In a family selected by its certificate, the reference applies f → fdd and then db → c. The displayed input iyxbdc remains iyxbdc. The competing rule b → dc would output iyxdcdc, so this unchanged example rules it out. Removing the example at smaller demonstration counts restores a one-rule explanation. The choice of family used only the certificate, before inspecting model outcomes.

## Run the certificate, then replay the model comparison

The fixture runs the one-rule search and the two-rule witness on the worked pair. The saved trajectories support a different check, counting displayed and hidden successes within matched families. The archive contains 1,440 new trajectories and 480 previously saved ones. Both steps run on CPU.

~~~sh
python -B verify_manifest.py
python -B replay_fixture.py
python -B reproduce.py --out replay
~~~

## References and materials

- [Paper and version history · arXiv](https://arxiv.org/abs/2611.24975)
- [Version 1 with appendix · HTML](https://arxiv.org/html/2611.24975v1)
- [Figure 1 executable fixture](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/fixtures/end_to_end.json)
- [Primary and witness effects](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)
- [Uniform and active input panel](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/BROADER_PANEL_READABLE.csv)
- [Identity-example certificate](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/worked_case.json)
- [Paper-to-artifact result map](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/docs/result-map.csv)
- [Interactive certificate explorer](https://huggingface.co/spaces/DQSWORDMAN/program-structure-certificates)
- [RobustFill, learning programs from examples](https://arxiv.org/abs/1703.07469)
