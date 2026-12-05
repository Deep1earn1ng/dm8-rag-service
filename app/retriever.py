# -*- coding: utf-8 -*-
"""向量化与检索"""


def embed(text):
    """TODO: 调用本地 embedding 模型（sentence-transformers / bge-small-zh）

    内网环境下模型文件要提前拷贝到 ./models 目录
    """
    return []


def split_document(text, chunk_size=500, overlap=50):
    """按段落切分，块之间保留重叠，避免语义被截断"""
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + chunk_size])
        start += chunk_size - overlap
    return chunks


def rank(query_vec, candidates):
    """TODO: 余弦相似度排序，返回 [(doc_id, score)]"""
    return []
