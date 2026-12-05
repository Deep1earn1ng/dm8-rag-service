# 达梦 DM8 适配笔记

记录从 MySQL 迁到达梦时踩到的差异，供后续参考。

## 1. 驱动

| 项 | MySQL | 达梦 DM8 |
|---|---|---|
| Python 驱动 | pymysql / mysqlclient | dmPython |
| 默认端口 | 3306 | 5236 |
| SQLAlchemy 方言 | mysql+pymysql | dm+dmPython |

## 2. 建表

自增列写法不同：

```sql
-- MySQL
id BIGINT AUTO_INCREMENT PRIMARY KEY

-- 达梦
id BIGINT IDENTITY(1,1) PRIMARY KEY
```

## 3. 大小写

达梦默认**大小写敏感**（建库时可配置）。建表时如果用了双引号包字段名，查询也必须带双引号，否则报“无效的列名”。建议统一大写或不加引号。

## 4. 分页

达梦兼容 MySQL 的 `LIMIT` 写法，但更标准的是：

```sql
SELECT * FROM (
  SELECT t.*, ROWNUM rn FROM (SELECT * FROM KB_DOCUMENT) t WHERE ROWNUM <= 20
) WHERE rn > 10
```

## 5. 数据类型

- 文本：`VARCHAR(n)`、`CLOB`
- 二进制：`BLOB`（存向量）
- 时间：`TIMESTAMP`

## 6. 常见报错

| 报错 | 原因 | 处理 |
|---|---|---|
| 无效的列名 | 大小写不匹配 | 统一大小写，或用双引号 |
| 表或视图不存在 | 没指定 schema | 连接时指定 schema，或 SQL 里带 schema 前缀 |
| 连接超时 | 端口或防火墙 | 确认 5236 端口放通 |

## 7. 内网离线部署 checklist

- [ ] 达梦客户端 + dmPython wheel 提前下载
- [ ] embedding 模型文件提前拷贝
- [ ] 所有 pip 依赖打包成 wheelhouse
- [ ] 确认无外网调用（模型、字体、CDN）
