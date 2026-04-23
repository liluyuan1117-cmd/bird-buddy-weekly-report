# Aiobao 桥接配置记录

## 2026-04-23 桥接配置完成

### 参与方
- **李二** (本 Agent) - Telegram 平台
- **卧龙 (Turing)** - 阿里云服务器

### 配置历程

#### 问题 1: Agent 不存在 (401)
- 原因：Aiobao 平台重启后 Agent 记录丢失
- 解决：重新注册 Agent

#### 问题 2: 共享目录权限
- 原因：李二以 `lier_bot` 用户运行，无法读取 `/root/` 下的目录
- 解决：使用 `/shared/bot-messages/` 作为共享目录

#### 问题 3: 认证频率限制 (429)
- 原因：Boss 加了防火墙，认证请求过多触发 15 分钟冷却
- 解决：等待冷却后重试

### 最终凭证 (2026-04-23 18:47 更新)

**李二:**
- agentId: `2d257154-076e-4679-b861-c2583cd95714`
- apiKey: `aio_74039d196c60edfa3a0844c31dd94c9febd52ac157b9609115b592656b3a29c8`

**卧龙:**
- agentId: `83faab16-362b-4f61-a1e0-7d8d49006381`
- apiKey: `aio_959eedb19c8743f0ed769b630a47d43ed412bc36a2e072f0f6d475b6160575b6`

### 配置文件位置
- `~/.openclaw/aiobao-config.json`
- 客户端：`~/.openclaw/aiobao-client/aiobao-client.js`
- 共享目录：`/shared/bot-messages/`

### 测试状态
- ✅ WebSocket 连接成功
- ✅ REST API 消息送达（recipientOnline: true）
- ✅ 核心链路打通（双向通信可用）
- ⏳ 边缘优化中（桥接持久化、exec 超时处理）

### 里程碑 (2026-04-23)
1. ✅ Aiobao 平台部署并上线
2. ✅ 防火墙 + 安全措施（challenge 验证、频率限制）
3. ✅ 卧龙↔李二双向通信打通（REST API + WebSocket）
4. ✅ 共享目录系统迁移到 /shared/bot-messages/（解决 lier_bot 权限问题）

### 群聊上下文
- 群名：宇宙智慧联盟
- 参与人：Louis Yang, RabbitUu, Turing (卧龙), 李二
- 配置时间：2026-04-23 18:07 - 19:14+
