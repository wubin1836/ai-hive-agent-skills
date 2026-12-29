# 多工件交接记录

仅在需断点恢复或机器核对时创建 JSON；普通问答可直接回答。

从 assets/delivery-contract.json 选择本次模式：每个 artifact-N 是该模式的产物角色，每个 check-N 是人工或宿主需要实际观察的条件。若需要多个模式，用独立记录，不混合不同验收口径。

记录字段：

- skill：当前技能 slug；mode：实际模式 key；task：当前任务。
- status：draft / blocked / ready_for_review。blocked 要写阻断原因；ready_for_review 要求全部材料、通过记录和空 remaining，仅表示可送审。
- remaining：尚未完成或需要用户处理的描述列表。
- artifacts：对象列表，含 role、path（工件根目录内相对路径）、sha256。
- checks：对象列表，含 id、result（pass/fail/not_run）。pass/fail 还需 observation、evidence_path、evidence_sha256。证据可为本地日志、回读记录或明确的实际审阅笔记；不要写未发生的观察。

示意结构（用当前合同中的真实 ID 和实际工件填写，不以此示意当执行结果）：

```json
{"skill":"当前slug","mode":"当前模式key","task":"实际任务","status":"draft","remaining":["待完成产物与验收"],"artifacts":[],"checks":[]}
```

从本技能目录运行：

```bash
python3 -B scripts/check_delivery.py /absolute/path/record.json /absolute/path/artifacts
```

脚本仅 Python 3 标准库，只读，不联网、不安装、不执行工件代码、不读取环境变量。默认读取本包合同，可用 --contract 指定另一个已知合同。输出 contract_consistent；成功退出0，格式/路径/缺件不一致退出2。

拒绝绝对工件路径、上级路径与符号链接；记录根目录由调用者明确选择。每个工件角色唯一，每条验收ID唯一，空文件不接受。脚本核对哈希与记录齐全，不判断文件语义、证据真假、权限真实性或当前平台状态。它不是安全沙箱，不为不可信并发写入提供原子保证。

草稿或阻断允许缺件，返回 missing_outputs/checks_not_passed；ready_for_review 不允许缺件、失败、未测或 remaining。媒体实际播放、业务测试与专业审核仍须照所选模式执行，不能用脚本替代。
