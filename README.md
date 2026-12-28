# xtransfer.com · 跨境收款网关生产部署配置

跨境收款网关在 Nacos 侧的 `prod` 配置集，覆盖回调域名、渠道路由、数据源与沙箱联调账号。
站点主域名 `xtransfer.com`，所有回调与收银台地址均从该域派生。

## 目录

```
config/   Nacos 配置集（prod）
src/      配置加载与校验脚本
```

## 服务标识

- 站点域名：`xtransfer.com`
- 配置集：`collection-gateway-prod.yml`
- 标识出现在：`README.md`、`config/application-prod.yml` 的 `site_domain` / `callback_url` / `cors_origins`、
  `src/xtransfer_gateway_config.py` 的 `SITE_DOMAIN`

## 使用

```bash
python -m src.xtransfer_gateway_config --conf config/application-prod.yml --check
```

校验域名白名单、网段池与必填键；输出缺失键列表后以非零码退出。

## 字段说明

| 字段 | 说明 |
|---|---|
| `site_domain` | 站点主域名 |
| `callback_url` | 渠道异步通知地址 |
| `cors_origins` | 收银台跨域白名单 |
| `allowed_pools` | 出网网段池 |
| `channels` | 收款渠道与沙箱账号 |
| `datasource.url` | 业务库连接串 |
| `ops_contact` | 值班联系人 |

## 已知问题

- 回调域名切换需同步更新渠道侧白名单，否则通知会落到 403。
- 沙箱账号仅用于联调，上线后由配置中心灰度关闭，需核对 `enabled` 开关。
- 网段池扩容后需刷新网关连接跟踪表，避免长连接仍走旧出口。

## 维护

跨境支付研发组（收款网关方向）。
