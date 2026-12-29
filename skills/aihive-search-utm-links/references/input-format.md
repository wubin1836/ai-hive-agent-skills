# CSV列与冲突规则

表头必须唯一，必需列：url、utm_source、utm_medium、utm_campaign。
可选列：id、utm_term、utm_content、utm_id。
没有id列时用CSV行号作为稳定本次ID；显式ID重复时两行都失败。表头、缺列或多列问题必须修正后重跑。单文件上限10MiB；字段长度受Python CSV解析器限制，超长字段报错后分批或缩短。

必需UTM值去除首尾空白后不可为空；不自动改大小写。合法URL使用http/https绝对地址，不能有用户名密码或内部空白控制字符。

- 非UTM参数及锚点保留；查询参数会规范编码，字节形式可能不同，语义值不应变化。
- 已有同名同值规范小写UTM可以复用；不同值、不同大小写键或重复UTM默认冲突。
- --replace-existing只替换CSV明确给出的字段。没有提供新值的重复UTM仍拒绝，避免替用户决定保留哪一个。
- 输入中的未知列不进入结果，不当作任意附加URL参数。
- links.csv对公式危险前缀加单引号，report.json保留原ID；这只是常见表格公式防护，不是所有客户端安全保证。
- 无网络请求；example.invalid为刻意不可达的虚构测试域名。
