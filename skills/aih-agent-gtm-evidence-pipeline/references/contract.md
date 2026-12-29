# 品牌增长 Agent 的证据与审批流程：数据合同

evidence每条source_id、claim、metric、value、unit、period_start/end、geo、estimated、source_ref、retrieved_at、license_status、limitations。
brief按fact/inference/opportunity/experiment分段，推断必须回指source_ids。
experiment含hypothesis、sample、primary_metric、budget_cap、stop_rule、owner、content_approval、publication_approval；后两项未获准保持pending。

## 领域负例

- Similarweb 月度估计不能冒充今天真实访问量。
- 只有公开社媒信息，不推断个人敏感信息或自动骚扰触达。

所有examples均为合成演练，字段中的example/demo/synthetic不代表真实平台回执。授权引用仅保存定位，不保存凭据。缺证据保持待核；不要改输入来强行通过。
