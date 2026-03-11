import React, { useState, useEffect, useCallback } from 'react'
import { useParams } from 'react-router-dom'
import { Play, Loader2, CheckCircle2, XCircle } from 'lucide-react'
import { fetchLesson, runCode } from '../api'
import InstructionPanel from './InstructionPanel'
import CodeEditor from './CodeEditor'
import ConsolePanel from './ConsolePanel'
import VisualizationPanel from './VisualizationPanel'
import './LessonView.css'

export default function LessonView({ onPass, completed = [] }) {
  const { lessonId } = useParams()
  const [lesson, setLesson] = useState(null)
  const [code, setCode] = useState('')
  const [running, setRunning] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    setLesson(null)
    setResult(null)
    setError(null)
    if (!lessonId) return
    fetchLesson(lessonId)
      .then(data => {
        setLesson(data)
        setCode(data.starter_code)
      })
      .catch(() => setError('Failed to load lesson'))
  }, [lessonId])

  const handleRun = useCallback(async () => {
    if (!lesson || running) return
    setRunning(true)
    try {
      const res = await runCode(code, lesson.id, lesson.ds_type)
      setResult(res)
      if (res.passed && onPass) onPass(lesson.id)
    } catch (e) {
      setResult({ stdout: '', stderr: 'Network error: could not reach backend.', timed_out: false, exit_code: -1, viz_data: null, passed: false })
    } finally {
      setRunning(false)
    }
  }, [lesson, code, running, onPass])

  useEffect(() => {
    const handler = (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault()
        handleRun()
      }
    }
    window.addEventListener('keydown', handler)
    return () => window.removeEventListener('keydown', handler)
  }, [handleRun])

  if (error) return <div className="lesson-error">{error}</div>
  if (!lesson) return <div className="lesson-loading">Loading lesson...</div>

  const isDone = completed.includes(lesson.id)

  return (
    <div className="lesson-view">
      <div className="lesson-top">
        <div className="lesson-title-bar">
          <div className="lesson-title-info">
            <span className={`topic-badge topic-${lesson.topic}`}>{lesson.topic.replace('_', ' ')}</span>
            <h1 className="lesson-heading">{lesson.title}</h1>
          </div>
          <div className="lesson-actions">
            {result && (
              result.passed
                ? <span className="status-badge pass"><CheckCircle2 size={14} /> Passed!</span>
                : <span className="status-badge fail"><XCircle size={14} /> Keep going</span>
            )}
            {isDone && !result && (
              <span className="status-badge done"><CheckCircle2 size={14} /> Completed</span>
            )}
            <button
              className="run-btn"
              onClick={handleRun}
              disabled={running}
              title="Run Code (Ctrl+Enter)"
            >
              {running
                ? <><Loader2 size={14} className="spin" /> Running...</>
                : <><Play size={14} /> Run Code</>
              }
            </button>
          </div>
        </div>
      </div>

      <div className="lesson-body">
        <InstructionPanel instructions={lesson.instructions} hints={lesson.hints} />
        <div className="editor-viz-split">
          <div className="editor-pane">
            <div className="pane-label">editor.py</div>
            <CodeEditor value={code} onChange={setCode} />
          </div>
          <div className="viz-pane">
            <div className="pane-label">Visualization</div>
            <VisualizationPanel vizData={result?.viz_data} topic={lesson.topic} />
          </div>
        </div>
        <ConsolePanel result={result} running={running} />
      </div>
    </div>
  )
}
