# dev-stack-router

零第三方依赖的 Python 3 命令行测算工具（MIT License），用于量化评估 **AI 辅助编码固定月度席位 vs 按量 API 网关的盈亏临界点**，以及 **10～100 人研发团队独立配额 vs 组织共享额度池（Dify / 多模态工作空间）的资源利用率**。

## 1. 快速开始（Python 3.10+ 标准库即可运行）

```bash
git clone https://github.com/violetlmy/dev-stack-router.git
cd dev-stack-router

# 1) 个人开发者工作负载路由测算（内置 3 类典型研发基线）
python3 dev_stack_router.py

# 带自定义每日 Token 参数测算
python3 dev_stack_router.py --days 22 --in-m 1.2 --out-m 0.3 --seat-usd 20

# 2) 企业多部门团队额度利用率与共享额度池降本审计
python3 quota_efficiency_audit.py
```

## 2. 三层 AI 研发工具链工程架构建议

结合脚本量化结果，推荐按负载特征拆分研发工具底座：

1. **高频交互编码层（按量折算 ≥ 固定席位 1.5x）**：采用免密核销的固定月度席位兜底高频交互开销；
2. **远端隔离执行层（长耗时重构任务）**：将 Claude Code 等终端 Agent 部署在云端独立 Linux 开发主机常驻运行，配合移动端随时查看额度与在线审阅 `git diff`，彻底规避本地休眠断连；
3. **统一协议网关与企业共享层（Dify / CI / 多部门协同）**：底层接入原生兼容 OpenAI SDK、Anthropic Messages 与 Google Gemini 三协议的统一 API 路由层，研发与非技术多模态工作台共享同一组织额度池并接入部门 SSO 权限治理。

## 3. 完整三层方案参数横评与延伸笔记（GitHub 站内文档）

关于各层级工具方案的详细架构对比表、云端 Linux 隔离主机与企业统一 API 工作空间选型清单，可继续查阅同作者维护的开源技术对比笔记仓：

- 👉 **[三层 AI 研发工具链全链路选型对比表（固定席位 / Claude Code 远端 Linux 主机 / 企业三协议统一网关）](https://github.com/violetlmy/ai-daichong)**
- 👉 **[多区域官方订阅汇率折算与免密核销方式技术横评](https://github.com/violetlmy/chatgpt-daichong)**

## License

MIT License
