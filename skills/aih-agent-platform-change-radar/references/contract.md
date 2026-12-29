# Agent 平台变化与能力退化雷达：数据合同

输入{as_of,max_age_days,before,after}，快照含product_id、trusted_hosts:[精确域名]、source_url、source_kind:official_documentation/official_product_page/third_party、observed_at:YYYY-MM-DD、availability、capabilities:{...}、affected_skills:[]。
脚本要求前后product_id和可信域名清单一致；跳域只给人工复核，不自动更新allowlist。仅比较结构化快照，不抓网页、不识别事实真伪。

## 领域负例

- Ori 页面仍 Waitlist：不能宣布已 GA。
- 第三方站使用相似域名：不替代官方入口。

所有examples均为合成演练，字段中的example/demo/synthetic不代表真实平台回执。授权引用仅保存定位，不保存凭据。缺证据保持待核；不要改输入来强行通过。
