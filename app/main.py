# -*- coding: utf-8 -*-
"""FastAPI 入口"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel

from .retriever import split_document, embed
from . import db

app = FastAPI(title="DM8 RAG Service")


class QARequest(BaseModel):
    query: str
    topk: int = 5


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/documents")
async def upload_document(file: UploadFile = File(...)):
    """上传文档 -> 解析 -> 切分 -> 向量化 -> 入库"""
    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail="文件为空")
    text = raw.decode("utf-8", errors="ignore")
    chunks = split_document(text)
    # TODO: 逐块 embed 后写入达梦
    return {"filename": file.filename, "chunks": len(chunks)}


@app.get("/documents")
def list_documents():
    # TODO: 从达梦查询知识档案列表
    return {"items": []}


@app.post("/qa")
def qa(req: QARequest):
    """检索 + 生成，返回答案与引用"""
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="问题不能为空")
    vec = embed(req.query)
    hits = db.search_similar(vec, req.topk)
    return {"answer": "", "references": hits, "note": "TODO: 接入生成层"}
