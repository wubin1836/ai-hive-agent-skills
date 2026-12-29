# 指标口径

只输入同一币种、同一报告窗口的聚合数。日期、时区和口径显式记录；脚本不会换汇、自动归因或连接店铺。

- impressions/clicks/orders为非负整数；spend/revenue/refunds为非负十进制数，最多6位小数。
- order_basis=click_attributed时输出orders/clicks；mixed_attributed时点击成交率为null，避免混用浏览归因。
- refund_basis=same_order_cohort表示退款只来自本报告订单群；现金周期cash_period可能有旧单退款，净收入与净ROAS为null。
- CTR=clicks/impressions；CPA=spend/orders；毛ROAS=revenue/spend；可比净ROAS=(revenue-refunds)/spend。不是利润；不含成本、税费等。
- 零分母为null，不能说零成本无限回报。CTR和转化率是小数比例，0.03即3%。
- 示例期望：CTR 0.030000；点击成交率0.040000；CPA50.000000；毛ROAS4.000000；净ROAS3.666667。

输入与输出都是聚合数据。运行不会发送、写文件或读取环境凭据。需要保存结果时由调用方按任务授权选择本地文件。不能把样例数字当用户真实业绩。
