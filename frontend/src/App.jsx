import React, { useEffect, useState } from 'react'
import { Routes, Route, Navigate, useParams, useNavigate } from 'react-router-dom'
import Sidebar from './components/Sidebar'
import LessonView from './components/LessonView'
import { fetchLessons } from './api'
import './App.css'

function LessonRoute({ lessons }) {
  const { topic, lessonId } = useParams()
  return <LessonView lessonId={lessonId} topic={topic} />
}

export default function App() {
  const [lessons, setLessons] = useState(null)
  const [completed, setCompleted] = useState(() => {
    try { return JSON.parse(localStorage.getItem('completed') || '[]') } catch { return [] }
  })

  useEffect(() => {
    fetchLessons().then(data => setLessons(data.topics))
  }, [])

  const markComplete = (id) => {
    setCompleted(prev => {
      const next = prev.includes(id) ? prev : [...prev, id]
      localStorage.setItem('completed', JSON.stringify(next))
      return next
    })
  }

  const firstLesson = lessons?.linked_list?.[0]?.id

  return (
    <div className="app-shell">
      <header className="app-header">
        <div className="app-logo">
          <span className="logo-icon">{'<>'}</span>
          <span className="logo-text">DSA Learn</span>
        </div>
        <div className="header-subtitle">Interactive Data Structures in Python</div>
      </header>
      <div className="app-body">
        <Sidebar lessons={lessons} completed={completed} />
        <main className="app-main">
          <Routes>
            <Route path="/" element={firstLesson ? <Navigate to={`/learn/linked_list/${firstLesson}`} replace /> : <div className="loading">Loading...</div>} />
            <Route path="/learn/:topic/:lessonId" element={<LessonView onPass={markComplete} completed={completed} />} />
          </Routes>
        </main>
      </div>
    </div>
  )
}
