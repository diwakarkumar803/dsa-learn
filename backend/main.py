from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from executor import run_code
from lessons.linked_list import LESSONS as LL_LESSONS
from lessons.stack import LESSONS as ST_LESSONS
from lessons.queue import LESSONS as QU_LESSONS

app = FastAPI(title="DSA Learn API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

ALL_LESSONS = LL_LESSONS + ST_LESSONS + QU_LESSONS
LESSON_MAP = {lesson["id"]: lesson for lesson in ALL_LESSONS}


class RunRequest(BaseModel):
    code: str
    lesson_id: str
    ds_type: str


def check_pass(viz_data: Optional[dict], expected_viz: dict) -> bool:
    if viz_data is None:
        return False
    if viz_data.get("type") != expected_viz.get("type"):
        return False
    actual = [str(x) for x in (viz_data.get("nodes") or viz_data.get("items") or [])]
    expected = [str(x) for x in (expected_viz.get("nodes") or expected_viz.get("items") or [])]
    return actual == expected


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/lessons")
def get_lessons():
    topics = {
        "linked_list": [],
        "stack": [],
        "queue": [],
    }
    for lesson in ALL_LESSONS:
        entry = {k: lesson[k] for k in ("id", "title", "topic", "order")}
        topics[lesson["topic"]].append(entry)
    for topic in topics:
        topics[topic].sort(key=lambda x: x["order"])
    return {"topics": topics}


@app.get("/api/lessons/{lesson_id}")
def get_lesson(lesson_id: str):
    lesson = LESSON_MAP.get(lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return {k: lesson[k] for k in ("id", "title", "topic", "order", "ds_type", "instructions", "starter_code", "hints")}


@app.post("/api/run")
def run(req: RunRequest):
    lesson = LESSON_MAP.get(req.lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")

    result = run_code(req.code, req.ds_type)
    passed = check_pass(result["viz_data"], lesson["expected_viz"])

    return {
        **result,
        "passed": passed,
    }
