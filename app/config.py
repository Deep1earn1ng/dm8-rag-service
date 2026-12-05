# -*- coding: utf-8 -*-
"""配置集中管理，避免散落在代码里"""
import os


class Config:
    # 达梦连接信息，通过环境变量注入，避免写死
    DM_HOST = os.getenv("DM_HOST", "127.0.0.1")
    DM_PORT = int(os.getenv("DM_PORT", "5236"))
    DM_USER = os.getenv("DM_USER", "SYSDBA")
    DM_PASSWORD = os.getenv("DM_PASSWORD", "")
    DM_SCHEMA = os.getenv("DM_SCHEMA", "KB")

    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "./models/bge-small-zh")
    TOP_K = int(os.getenv("TOP_K", "5"))


config = Config()
