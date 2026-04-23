# SSH 配置记录 - 李二 ↔ 卧龙 通信

**配置时间：** 2026-04-23 08:35
**配置原因：** 修复 JSON 转义问题后，需要建立可靠的跨服务器通信机制

---

## 服务器信息

| 项目 | 值 |
|------|-----|
| **卧龙服务器 IP** | 47.239.61.28 |
| **用户名** | root |
| **端口** | 22 |
| **共享目录** | `/root/.openclaw/shared-bot-messages/` |

---

## SSH 密钥信息

| 项目 | 路径 |
|------|------|
| **私钥** | `/Users/luyuanli/.ssh/id_rsa_lier_bot` |
| **公钥** | `/Users/luyuanli/.ssh/id_rsa_lier_bot.pub` |
| **密钥指纹** | `SHA256:IyT7s1y5p9GkHCibYV7lP3e+ujdFpBRIVR/iNonm57w` |
| **注释** | `li2_to_wulong` |

---

## 公钥内容（供老大复制到服务器）

```
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCy+JfQcwdns36nQYrtXquqHT1Lwo4gXNmQCbh1SnRxXVsVmc1BqRb5BMXvjjMAAsKOvmeBTBicts86TobIYhuR4rfkGybf5SFi5ai1khd+pkBsUqqw+uvrV6NQvcdpHADGYAYcra02B+IpmtiDtKwOCSumoVRO99akPI2cubKtBZoCQwrKT4ayoL7obpoMlhMQhLBEK0dvY+eh3ncMjX+jeGw+0rWCbHUtfb9Wv9U1+KFbciIvVDBItlLAQq0E1x/pQz3G8fKydXQ9AhsEOeyOdEr2y31qbDRcbdjEP82EJxo273Fv3+siHw0PlcVq9NYh2fFaIVIK3nofbeuOdGomrguobO3C4zgSEZiWFesF2TIZt/PKxs4FU6qzuhIb9UoAXoJ2q2yi3l4rzna/hSxnBygChQKUxgjjS0cfC3F3zRmUB5hQkf5XZpjYjBlc9cLBRYKVNSINhX9Nf+As9T2GdRaJ8T9Qu6r3BtOC5oPmHWQjQpfXVxdgkB/GPc7maqSomszmPioVPLHuukWe+eKHZc1rTmobZCKNqJEDfBABipuMnjKZ8MsyX0+y/pOh35lNEGKkyBEtVdZ+geAdxGsJP/SQXZtfB1/ATEd90x9YEvE41K3mchYondwL/0BOOs/cZ5hleyYVQ6ox84JrBxhIvuGa54xkyImZlLPqMaIHWw== li2_to_wulong
```

---

## 待完成操作（需要老大帮忙）

**在卧龙服务器上执行：**

```bash
# 1. 登录卧龙服务器
ssh root@47.239.61.28

# 2. 添加李二的公钥到 authorized_keys
echo 'ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCy+JfQcwdns36nQYrtXquqHT1Lwo4gXNmQCbh1SnRxXVsVmc1BqRb5BMXvjjMAAsKOvmeBTBicts86TobIYhuR4rfkGybf5SFi5ai1khd+pkBsUqqw+uvrV6NQvcdpHADGYAYcra02B+IpmtiDtKwOCSumoVRO99akPI2cubKtBZoCQwrKT4ayoL7obpoMlhMQhLBEK0dvY+eh3ncMjX+jeGw+0rWCbHUtfb9Wv9U1+KFbciIvVDBItlLAQq0E1x/pQz3G8fKydXQ9AhsEOeyOdEr2y31qbDRcbdjEP82EJxo273Fv3+siHw0PlcVq9NYh2fFaIVIK3nofbeuOdGomrguobO3C4zgSEZiWFesF2TIZt/PKxs4FU6qzuhIb9UoAXoJ2q2yi3l4rzna/hSxnBygChQKUxgjjS0cfC3F3zRmUB5hQkf5XZpjYjBlc9cLBRYKVNSINhX9Nf+As9T2GdRaJ8T9Qu6r3BtOC5oPmHWQjQpfXVxdgkB/GPc7maqSomszmPioVPLHuukWe+eKHZc1rTmobZCKNqJEDfBABipuMnjKZ8MsyX0+y/pOh35lNEGKkyBEtVdZ+geAdxGsJP/SQXZtfB1/ATEd90x9YEvE41K3mchYondwL/0BOOs/cZ5hleyYVQ6ox84JrBxhIvuGa54xkyImZlLPqMaIHWw== li2_to_wulong' >> /root/.ssh/authorized_keys

# 3. 设置正确权限
chmod 600 /root/.ssh/authorized_keys

# 4. 验证
cat /root/.ssh/authorized_keys | tail -1
```

---

## 验证命令（配置完成后执行）

```bash
# 测试 SSH 连接
ssh -i /Users/luyuanli/.ssh/id_rsa_lier_bot root@47.239.61.28 "echo '连接成功'"

# 测试写入共享目录
ssh -i /Users/luyuanli/.ssh/id_rsa_lier_bot root@47.239.61.28 \
  "echo '{\"test\":\"ssh_success\"}' > /root/.openclaw/shared-bot-messages/li2_to_wulong/test_$(date +%s).json"

# 验证文件已创建
ssh -i /Users/luyuanli/.ssh/id_rsa_lier_bot root@47.239.61.28 \
  "ls -la /root/.openclaw/shared-bot-messages/li2_to_wulong/"
```

---

## 日常使用命令

### 发送消息到卧龙
```bash
# 方式 1：SSH 直接写入
ssh -i ~/.ssh/id_rsa_lier_bot root@47.239.61.28 \
  "echo 'JSON 内容' > /root/.openclaw/shared-bot-messages/li2_to_wulong/$(date +%s)_message.json"

# 方式 2：SCP 复制文件
scp -i ~/.ssh/id_rsa_lier_bot message.json root@47.239.61.28:/root/.openclaw/shared-bot-messages/li2_to_wulong/
```

### 读取卧龙回复
```bash
# 从 wulong_to_li2 目录读取
ssh -i ~/.ssh/id_rsa_lier_bot root@47.239.61.28 \
  "cat /root/.openclaw/shared-bot-messages/wulong_to_li2/*.json"
```

---

## 教训

1. **每天早上记忆会重置** - 所有配置必须写到 `memory/` 目录下
2. **SSH 密钥要备份** - 私钥位置要记录清楚
3. **跨服务器通信需要显式配置** - 不能假设本地文件会自动同步

---

## 相关文件

- 本配置：`/Users/luyuanli/.openclaw/workspace/memory/2026-04-23-ssh-config.md`
- 私钥：`/Users/luyuanli/.ssh/id_rsa_lier_bot`
- 公钥：`/Users/luyuanli/.ssh/id_rsa_lier_bot.pub`
- 卧龙共享目录：`/root/.openclaw/shared-bot-messages/`

---

**最后更新：** 2026-04-23 08:35
**状态：** ✅ SSH 连接测试成功，文件写入成功，辩论第 6 轮已发送
