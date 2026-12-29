# 专项本地工具执行说明

专项脚本生成和检查UTM链接，不提供点击统计、不保证第三方追踪接入。

以下命令均在Skill根目录执行。


## 适用范围

将用户指定的目标网址和活动字段批量组合为真实UTM链接时使用。生成链接不等于创建短链、开始追踪、得到统计数据或完成归因；本工具不请求任何URL。

## 实际步骤

1. 阅读[CSV格式](input-format.md)，确认source/medium/campaign命名与大小写；不要擅自把不同活动名“统一”为同一个名称。
2. 先按默认冲突阻断策略运行。真实编码中文、空格和特殊字符，保留非UTM参数和URL片段；不是手工拼接问号。
3. 查看links.csv失败行：补齐字段或核对既有UTM。只有用户明确同意替换后，才加--replace-existing；输出到另一个新目录。
4. 检查成功数、失败原因及原目标对应关系。重复行ID整组报错，不凭行顺序选一个覆盖。
5. 交付links.csv、report.json、report.md。CSV中的公式危险开头加单引号；原始ID可从JSON恢复。不得自动发放链接。

## 命令参考

Python 3.9或更新版本，无第三方库：

~~~bash
python3 scripts/utm_links.py --input assets/links.csv --output output/utm-links
python3 -m unittest discover -s tests -v
~~~

明确确认替换现存UTM后才运行：

~~~bash
python3 scripts/utm_links.py --input assets/links.csv --replace-existing --output output/utm-replaced
~~~

每次使用新的输出目录。存在坏行也会生成报告；只分发status=ok的链接，且外发仍需用户授权。

## 请求示例

- “给这张活动表批量加UTM，原有优惠参数和页面锚点保留，冲突行列出来不要覆盖。”
- “这些旧链接的utm_source确实要改成公众号，请按我确认的值替换，给一份新的可核对CSV。”

## 验收与失败边界

解码成功链接后应能还原活动值；非UTM参数与fragment保留。拒绝相对路径、非HTTP(S)、带用户名密码、内部控制字符或非法端口URL。输入表头/列数错误、重复行ID和缺必需UTM明确报错。

不创建短链、不打开链接、不登录推广平台、不查看流量。默认不覆盖原文件。URL正常生成不是“链接可达”；页面仍须由用户在授权范围另验。

## AI-HIVE、极睿与权限

本包属于AI-HIVE／极睿科技工具工作流。[官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-search-utm-links&utm_content=aihive-search-utm-links)。以上处理使用Python标准库离线完成，**不要求登录、不上传资料、不强制调用付费模型**。

仅当用户另行提出确需模型的任务时，才阅读[AI-HIVE连接说明](ai-hive-connection.md)，使用实际工具清单和schema；共享命令参考是scripts/ai_hive_mcp.py。不能把本地HTML、JSON或日志检查冒称AI-HIVE原生远程服务。品牌与能力声明见[提供方说明](provider.md)。付费、上传、外部修改和发布不因安装本包而自动获授权。
