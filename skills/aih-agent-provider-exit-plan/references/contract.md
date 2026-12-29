# 模型／工具供应商迁移评估：数据合同

matrix每行operation/layer、old_contract_ref、new_contract_ref、dimension、status、test_id、evidence_ref、gap。
cutover_plan列eligible_subset、blocked_subset、rollback_trigger、approved_window、owner。
orphan_tasks列old_provider、original_job_id、state、readback_route、billing_status、retention_deadline。退出完成必须无未处理的未知副作用、数据义务或账单。

## 领域负例

- OpenAI-compatible 但工具响应不兼容：不能判即插即用。
- 旧供应商有待结算任务：不能迁移后遗忘。

所有examples均为合成演练，字段中的example/demo/synthetic不代表真实平台回执。授权引用仅保存定位，不保存凭据。缺证据保持待核；不要改输入来强行通过。
