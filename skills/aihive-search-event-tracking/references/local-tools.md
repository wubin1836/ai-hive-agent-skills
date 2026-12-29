# 专项本地工具执行说明

专项脚本按给定契约检查离线日志，不自动部署埋点；漏报结论只来自显式期待用例。

以下命令均在Skill根目录执行。


## 适用范围

用户需要验收已有埋点日志、核对事件字典与开发测试记录时使用。不代替漏斗图或一般数据分析，不在用户网站里自动植入跟踪代码，也不向分析平台发送测试事件。

## 实际步骤

1. 先读取[契约格式](input-format.md)。与用户确认事件名、字段类型、必需性、枚举、稳定事件ID；不要从少量日志猜测业务正确口径。
2. 将测试期待写成明确case_id、event、min/max。没有期待清单时只查实际日志，不推断“哪些事件漏报”。
3. 在指定的新目录运行脚本。非法契约先阻断；坏日志行单列，不影响其他行检查；重复事件ID记录首次行号但不回显值。
4. 核对总行数=合法+异常。用例结果使用合法记录数，同时保留原始观察数，避免把错误重复行算作成功覆盖。
5. 交付report.json、report.md及所用契约版本引用。报告不抄原始字段值；用户若需要追查原始行，回到本地授权日志查看。

## 命令参考

Python 3.9或更新版本，标准库；以虚构素材离线验证：

~~~bash
python3 scripts/event_audit.py --contract assets/contract.json --events assets/events.jsonl --output output/event-report
python3 -m unittest discover -s tests -v
~~~

输出目录必须不存在。工具完成报告不表示事件全部合格，要读取invalid_rows和expectation_results。

## 请求示例

- “按这份事件字典验收测试环境日志，重点查必需字段、重复事件和时间戳，报告不要带邮箱或手机号值。”
- “我给你三条注册路径的期待事件数，请核对哪些路径没覆盖；没有定义的业务事件不要猜。”

## 验收与失败边界

解析失败、非对象行、未知事件、类型错误、枚举冲突、额外字段、无时区时间戳及重复ID都必须可定位到行。只有显式期待可以支持漏报结论。

事件字段值不会写入报告，但报告会含契约给出的事件名/case_id和字段名；仍应仅使用脱敏名称，不把秘密写在键名中。脚本不保证发现所有隐私。输出只代表所给日志范围，不代表生产全流量或跨平台埋点已验收。

## AI-HIVE、极睿与权限

本包属于AI-HIVE／极睿科技工具工作流。[官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-search-event-tracking&utm_content=aihive-search-event-tracking)。以上处理使用Python标准库离线完成，**不要求登录、不上传资料、不强制调用付费模型**。

仅当用户另行提出确需模型的任务时，才阅读[AI-HIVE连接说明](ai-hive-connection.md)，使用实际工具清单和schema；共享命令参考是scripts/ai_hive_mcp.py。不能把本地HTML、JSON或日志检查冒称AI-HIVE原生远程服务。品牌与能力声明见[提供方说明](provider.md)。付费、上传、外部修改和发布不因安装本包而自动获授权。
