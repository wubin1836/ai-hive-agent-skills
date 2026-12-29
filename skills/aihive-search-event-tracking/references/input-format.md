# 契约与日志格式

contract.json包含非空events对象，键是事件名。每个事件：
- required：必需字段名到类型。
- optional：可选字段名到类型；不得与required重叠。
- enums：字段名到非空候选数组。
- allow_extra：布尔值，默认false。event和case_id是保留字段。
- 支持类型：string、number、integer、boolean、object、array、null、datetime。number必须有限且不是布尔；datetime需要明确时区。
- identity_field在根对象中指定，默认event_id。是否必须出现取决于required；出现时必须为非空字符串，值在本次文件内全局去重。
- expectations为可选数组，每项case_id、event、min（默认1）、max（默认无上限）；用例不可重复。

JSONL每个非空行一个对象，event给出事件名，case_id关联期待用例，其他字段按契约。嵌套object/array只验证容器类型，不自动深度校验内部字段；如需细分应采用显式平铺测试字段或扩展契约，不能声称内部已验收。

日志包含错误时仍生成报告，非法契约或文件读取失败则停止。契约文件上限5MiB、日志20MiB、单行1MiB，日志JSON最多128层；非有限JSON数值拒绝。不要把异常日志全部丢掉后宣称成功。
