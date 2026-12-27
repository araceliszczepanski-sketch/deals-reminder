# 🐑 deals-reminder 薅羊毛优惠提醒

每天自动抓**公开**优惠信息，生成一份 markdown 日报，可推送到微信 / 企业微信 / Telegram。
免费引流用：日报发抖音/小红书/公众号，粉丝多了接广告或卖会员。

> 只抓公开 RSS，不登录账号、不绕验证码、不自动下单。价格/库存以商品页为准。

## 快速开始

```bash
python3 main.py            # 生成 output/今天日期.md 和 output/latest.md
python3 main.py --limit 20 # 每个来源最多 20 条
python3 main.py --push     # 生成并推送（需先配环境变量）
```

零依赖，只用 Python 3.10+ 标准库。

## 自定义来源和关键词

编辑 `deals_reminder/sources.py`：
- `RSS_SOURCES`：增删公开 RSS 源
- `KEYWORDS`：只保留标题含这些词的优惠（券、秒杀、补贴…），设为 `[]` 不过滤

## 推送说明

密钥只放环境变量 / GitHub Secrets，**不要写进代码、不要提交到仓库**。

| 渠道 | 环境变量 | 说明 |
|---|---|---|
| 企业微信群机器人 | `WECHAT_WEBHOOK` | 群设置→机器人→添加，复制 webhook |
| Server酱（推个人微信） | `SERVERCHAN_KEY` | sct.ftqq.com 登录拿 SendKey |
| Telegram | `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` | BotFather 建机器人 |

本地示例：
```bash
export SERVERCHAN_KEY=你的SendKey
python3 main.py --push
```

## 每天自动跑（GitHub Actions，免费）

1. 把本项目推到你的 GitHub 仓库
2. 仓库 Settings → Secrets and variables → Actions，添加上面的环境变量（想推哪个加哪个）
3. `.github/workflows/daily.yml` 已配好：每天北京时间 09:00 自动生成日报、推送、并把日报提交回仓库 `output/`
4. 也可在 Actions 页手动点 Run workflow 立即跑一次

本地定时（可选）：`crontab -e` 加 `0 9 * * * cd 项目目录 && python3 main.py --push`

## 目录

```
main.py                  入口
deals_reminder/
  sources.py             公开 RSS 来源 + 关键词过滤
  render.py              渲染每日 markdown
  notify.py              微信/企业微信/Telegram 推送
output/                  每日日报（latest.md 为最新）
.github/workflows/       每日自动运行
```

## 注意

- 优惠信息来自公开渠道，可能过期或限量，下单前核对
- 遵守各来源站点的使用条款，控制抓取频率
- 本工具不自动抢券/下单/付款
