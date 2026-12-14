# 官方连续计算的离线示例

使用官方 `guancli analyze pipeline`。全部输入均为合成数据，只读取本地文件。已用 1.0.80 复跑，汇总与相除的精确结果和 1.0.77 一致。

从仓库根目录执行，结果目录必须尚不存在且位于私有位置：

```bash
guancli analyze pipeline examples/local-analysis-plan/plan.json --validate
guancli analyze pipeline examples/local-analysis-plan/plan.json --output-dir /tmp/guanyuan-local-analysis-example
```

预期 Amount 为 0.30，Ratio 的精确分数为 1/3，显示 33.33%。1.0.77 的 stdout 是 `analysis-pipeline-delivery/v2` 回执。检查 `status` 后，从 `outputs[].resultFile` 读取实际结果文件，路径相对结果目录。文件中的 `analysis-pipeline/v1`、`columns` 和 `rows` 仍用于后续计算，本例的文件名是 `result-1.json`。新版回执的 `previewRows` 和 `previewMarkdown` 用于展示，旧回执里的 `csvFile` 与 `markdownFile` 在新版不再提供。原始输入路径相对 `plan.json`，展示单位由计划提供。

completeInput:true只是调用方声明，真实取数须另证来源范围、业务粒度、行数和分页完结。官方会拒绝已达到上限、非零offset或rowCount不符的完整表；不能靠该声明把样本变成全量。--validate不读取数据，计划通过不代表输入有效或口径正确。不得向CLI交入未受信任路径；宿主须先快照授权文件，连file回执指向的实际行文件也要一起处理。

1.0.80 的小结果回执增加了可选的 `exactRows`。此例 Amount 附带 `exactDecimal: "0.3"`，Ratio 附带 `decimalApprox: "0.3333333333333333"`。继续计算时读取完整结果文件里的 3/10 与 1/3。完整来源与限制见[官方兼容说明](../../references/official-cli-compatibility.md)。
