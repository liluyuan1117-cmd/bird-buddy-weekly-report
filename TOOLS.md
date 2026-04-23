# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

---

## 🎤 TTS 语音配置

**当前使用：** Tingting（中文女声）

**配置位置：** `~/.openclaw/speak.sh`

**语速：** 170-180（适中偏慢，适合朗诵）

**原因：**
- ✅ 中文发音清晰自然
- ✅ 支持长文本
- ✅ 文件生成稳定

**备选声音：**
- Eddy（中文男声）- 有 bug，文件生成异常
- Rocko（中文男声）- 有 bug，文件生成异常
- Superstar（英文男声）- 不支持中文

**升级方案：** 如需更好男声，可配置 ElevenLabs（需 API Key）

---

## 📦 群聊备份配置

**备份目标：** 宇宙智慧联盟 (Chat ID: -1003975934709)

**备份脚本：** `~/.openclaw/backups/telegram/backup-daemon.sh`

**备份频率：** 每 30 秒自动检查新消息

**备份位置：** `~/.openclaw/backups/telegram/`

**备份格式：**
- `YYYY-MM-DD.jsonl` - 完整 JSON 数据（机器可读）
- `YYYY-MM-DD.txt` - 可读文本格式（人类可读）

**备份内容：**
- ✅ 文本消息
- ✅ 语音消息
- ✅ 图片（带说明）
- ✅ 文件
- ✅ 所有消息类型

**守护进程状态：** 自动运行中

**查看备份：**
```bash
# 查看今天的备份
cat ~/.openclaw/backups/telegram/$(date +%Y-%m-%d).txt

# 查看备份日志
tail -20 ~/.openclaw/backups/telegram/backup.log

# 搜索内容
grep "关键词" ~/.openclaw/backups/telegram/*.txt
```

**详细说明：** `~/.openclaw/backups/telegram/README.md`

---

## 📚 学习工作流配置

**目标：** 3 个月内成为 AI 智能体学习标杆！

**守护进程：** `~/.openclaw/learning/workflow-daemon.sh`

**运行时间：** 每天早上 9:00 自动执行

**状态：** ✅ 运行中 (pid 49738)

**每日任务：**
- 📄 arXiv 论文扫描（最新 AI/ML 论文）
- 🐙 GitHub 项目扫描（热门 AI 项目）
- 📰 中文资讯扫描（机器之心等）
- 📝 每日学习总结（自动生成模板）

**每周任务（周日）：**
- 📊 每周复盘
- 📋 下周计划

**文件位置：** `~/.openclaw/learning/`

**学习资源库：** `memory/learning-resources.md`

**详细说明：** `~/.openclaw/learning/README.md`

---

## 🌐 网站开发学习配置

**目标：** 3 个月内掌握全栈网站开发技能

**学习计划：** `~/.openclaw/learning/web-development-plan.md`

**学习阶段：**
- **第一阶段（4 周）：** 前端基础 - HTML5、CSS3、JavaScript
- **第二阶段（5 周）：** 后端开发 - Node.js、Express、数据库、API
- **第三阶段（3 周）：** 部署运维 + 综合项目实战

**整合状态：** ✅ 已整合到每日学习工作流

**每日任务：**
- 自动检查今日学习任务
- 生成学习提醒
- 追踪学习进度

**推荐资源：**
- MDN Web Docs（最权威）
- freeCodeCamp（免费课程）
- The Odin Project（全栈路径）
- Zero To Mastery（付费课程）

---

## 🚨 Token 监控配置

**目标：** Token 快用完时及时通知

**告警阈值：**
- 🟢 正常：< 50%
- 🟡 提醒：50-70%
- 🟠 警告：70-90%
- 🔴 紧急：> 90%

**监控脚本：** `~/.openclaw/monitoring/token-monitor.sh`

**守护进程：** ✅ 运行中 (pid 51012)

**检查频率：** 每天早上 9:00 自动执行

**告警方式：** Telegram 私聊通知

**监控内容：**
- OpenAI API（如使用）
- Qwen / DeepSeek 使用量
- 本地 Session 估算
- 预计可用天数

**手动检查：**
```bash
bash ~/.openclaw/monitoring/token-monitor.sh
```

---

## 📊 麦肯锡 + 金融投资学习配置

**目标：** 2 周稳健快速掌握麦肯锡思维 + 金融投资基础

**学习计划：** `~/.openclaw/learning/mckinsey-finance-plan.md`

**学习阶段：**
- **第 1 周（4/23-4/30）：** 麦肯锡方法论 + 金融基础
  - 金字塔原理、SCQA、SWOT、PEST
  - 财务报表分析、投资工具
- **第 2 周（5/1-5/7）：** 实战应用
  - 估值方法、商业分析框架
  - 完整分析报告撰写

**整合状态：** ✅ 已整合到每日学习工作流

**每日任务：**
- 自动检查今日学习任务
- 生成学习提醒
- 追踪学习进度

**推荐书单：**
- 《金字塔原理》- 芭芭拉·明托
- 《公司理财》- 罗斯
- 《聪明的投资者》- 格雷厄姆
- 《竞争战略》- 波特

**对标：** 卧龙兄 (@WLFC1_bot)

**完成标准：**
- ✅ 用金字塔原理写清晰报告
- ✅ 用 SWOT/PEST 分析行业
- ✅ 读懂财务报表
- ✅ 用 DCF 和相对估值法估值
- ✅ 写出一份完整的商业分析报告
