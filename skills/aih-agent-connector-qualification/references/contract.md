# SaaS 连接器身份与权限验收：数据合同

qualification 包含 connection_id、provider、environment、caller_identity_ref、service_identity_ref、expected_tenant、observed_tenant、expected_account、observed_account、identity_evidence_ref、checked_at。
permissions 每行 action、resource、required_scopes、granted_scopes、entitlement、authorization_ref、status；status为allowed_read / needs_write_approval / blocked / unverified。
negative_tests 每行 case、sandbox_scope、approval_ref、method、observed_result、evidence_ref；未实际测填not_tested，不用预期结果冒充观察。

## 领域负例

- 公司 A 身份试图写公司 B CRM：拒绝。
- 只有 MCP URL 没有 OAuth：不得判 ready。
- 公开工具目录有动作但账号无 entitlement：保持不可执行。

所有examples均为合成演练，字段中的example/demo/synthetic不代表真实平台回执。授权引用仅保存定位，不保存凭据。缺证据保持待核；不要改输入来强行通过。
