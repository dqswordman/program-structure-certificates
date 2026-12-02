# 只改一个示例，就能排除全部单规则程序

Wenzhang Du · v1.1.0 · 2026-12-01

[下载报告 PDF](report.zh.pdf)

用两条规则生成的六个示例，可能用一条规则也能全部解释。穷举每个合法的单规则程序，可以证明更换第六个示例后，两条规则是否确实必需。在共享五个示例的 120 个家族里，Qwen3-8B 解出了 67 道对照题、12 道确实需要双规则的题。它通过隐藏区分样例的比例上升 9.17 个百分点，但在两条参考规则都被触发的新字符串上，双规则题的输出一致率只有 2.76%。三种测试衡量的是不同的能力。

## 两个解释都能拟合题面，直到第六个示例改变

RobustFill 从输入输出示例学习字符串变换。这里要问的是，在规定的规则语言里，示例本身要求怎样的程序。只要题面还容许更短的解释，模型就可能靠捷径答对全部展示样例。固定参考程序、只换一个示例，可以在运行模型前证明题目对程序长度的要求发生了什么变化。

对照题的六个展示样例都容许把 exa 替换为 azy，例如 iiiexa → iiiazy。双规则参考程序也能解释全部样例。把最后一对换成 wbawex → wbayzw，捷径就会原样返回输入，参考程序则先得到 wbawazw，再得到 wbayzw。前五个示例完全相同。

![图中比较对照与分离样例，以及单规则捷径和双规则参考程序。](figures/construction.png)

固定五个示例和参考程序，新换的第六例排除了图中的单规则捷径。穷举所有合法单规则，再执行双规则见证程序，才确立新的最短长度。

[来源](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/fixtures/end_to_end.json)

## 穷举给出下界，执行参考程序给出上界

一条规则会替换某个字面串的所有不重叠出现。字母表有限，规则左侧含一至三个字符，右侧至多三个。验证器枚举每条合法规则，检查它能否解释全部展示样例。只要有一个输出改变，就可以排除零规则的恒等程序。

对照题至少有一条单规则解，配对题没有单规则解，已知的双规则程序则在两题都能运行成功。上下界相合，最短长度因而分别为一与二。即使同一长度还存在多个解，长度结论在这套语言内仍成立。

## 题面完成率下降，隐藏区分样例的通过率却上升

共享五个示例时，120 个家族各提供一对题。Qwen3-8B 在对照题和双规则题上分别完成 67 道和 12 道，下降 45.83 个百分点（下降幅度的配对 95% 区间为 36.67 至 55.00）。Olmo-3-7B-Think 分别完成 52 道和 15 道。两侧都要求程序满足全部题面样例。

![共享五个示例时，两种模型的题面完成率都降低，隐藏区分样例的成功率均提高。](figures/paired-comparison.png)

120 个家族各有一对共享五个示例的题。点为排除捷径的题减对照题，线为逐项配对 95% 区间。隐藏样例专门用于区分候选程序。

[来源](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)

隐藏测试专门选择能区分程序的输入输出对，两份提示均未展示它。Qwen 的通过率上升 9.17 个百分点（4.17 至 15.00），Olmo 上升 11.67（6.67 至 17.50）。差值按参考家族配对，给出逐项区间。在共享三个到六个示例的完整实验中，共享三或四个时有 119 个家族通过认证，共享五或六个时有 120 个。

每个模型均有 120 个配对家族。这一行设定为五个共享样例加一个改变的样例，Δ 是双规则必需题减对照题。在全部八个设置中，题面完成率下降 23.53–45.83 个百分点，隐藏样例通过率上升 8.40–13.45 个百分点。

| 模型 | 题面，对照 → 分离 | 题面差值（百分点） | 隐藏配对差值（百分点） |
| --- | --- | --- | --- |
| Qwen3-8B | 67 → 12 / 120 | −45.83 [−55.00, −36.67] | +9.17 [+4.17, +15.00] |
| Olmo-3-7B-Think | 52 → 15 / 120 | −30.83 [−40.83, −20.83] | +11.67 [+6.67, +17.50] |

[来源](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)

## 证书能说明什么，新字符串还要测什么

专门挑出的区分样例只检验一种行为。另一项测试为每个家族抽取 32 个均匀输入和 32 个同时触发两条参考规则的输入。共享五个示例时，在双规则题上，Qwen 在第二类输入上的一致率为 2.76%，Olmo 为 2.01%。所有设置的范围为 1.93% 至 5.78%。

3,840 个均匀输入中，有 3,325 个在参考程序下保持原样。选哪些输入，直接决定一致率能检验什么。证书证明的是展示样例所需要的最短解释。程序到了新字符串上表现如何，还要给出这些字符串的分布。

## 一个原样输出也能排除捷径

有个家族的参考程序依次执行 f → fdd 和 db → c，展示串 iyxbdc 保持不变。但候选规则 b → dc 会输出 iyxdcdc，因此这个看似毫无变化的示例排除了它。在展示示例较少的设置中，拿掉这一例便重新出现单规则解。选这个家族依据的是证书变化，选取时尚未查看模型结果。

## 先核验证书，再复算模型比较

示例程序对上述配对题实际执行单规则搜索和双规则见证程序。随后可以读取轨迹，在同一家族内比较题面与隐藏样例的表现。材料包括新增的 1,440 条轨迹与先前保存的 480 条。两步均可用 CPU 完成。

~~~sh
python -B verify_manifest.py
python -B replay_fixture.py
python -B reproduce.py --out replay
~~~

## 引用与材料

- [预印本与版本记录 · arXiv](https://arxiv.org/abs/2611.24975)
- [v1 全文与附录 · HTML](https://arxiv.org/html/2611.24975v1)
- [图 1 可执行实例](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/fixtures/end_to_end.json)
- [主面板与隐藏配对结果](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/PRIMARY_PANEL_READABLE.csv)
- [均匀与规则激活输入结果](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/results/BROADER_PANEL_READABLE.csv)
- [恒等样例证书](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/worked_case.json)
- [论文至归档的结果映射](https://github.com/dqswordman/program-structure-certificates/blob/v1.0.0/docs/result-map.csv)
- [交互式证书示例](https://huggingface.co/spaces/DQSWORDMAN/program-structure-certificates)
- [RobustFill，从示例学习程序](https://arxiv.org/abs/1703.07469)
