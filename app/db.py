# -*- coding: utf-8 -*-
"""达梦 DM8 连接与数据访问

注意：达梦的驱动是 dmPython，不是 pymysql；连接串和部分语法也有差异。
详见 docs/dm8-notes.md
"""
from contextlib import contextmanager

try:
    import dmPython
except ImportError:  # 内网环境可能没装，先允许导入失败
    dmPython = None

from .config import config


def get_connection():
    """建立达梦连接"""
    if dmPython is None:
        raise RuntimeError("dmPython 未安装，请在达梦客户端环境执行 pip install dmPython")
    return dmPython.connect(
        user=config.DM_USER,
        password=config.DM_PASSWORD,
        server=config.DM_HOST,
        port=config.DM_PORT,
    )


@contextmanager
def db_cursor():
    conn = get_connection()
    cur = conn.cursor()
    try:
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()


def insert_document(doc_id, title, content, vector_blob):
    """TODO: 写入知识档案表

    sql = "INSERT INTO KB_DOCUMENT (DOC_ID, TITLE, CONTENT, VECTOR) VALUES (?, ?, ?, ?)"
    """
    raise NotImplementedError


def search_similar(vector, topk):
    """TODO: 向量检索

    阶段一：全表取出后本地算余弦相似度（数据量小时够用）
    阶段二：换 FAISS 或达梦向量扩展
    """
    return []
