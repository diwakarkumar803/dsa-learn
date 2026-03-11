import React, { useState } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { ChevronDown, ChevronRight, CheckCircle2, Circle, Link, Layers, GitCommitHorizontal } from 'lucide-react'
import './Sidebar.css'

const TOPIC_META = {
  linked_list: { label: 'Linked List', icon: Link, color: 'var(--ll-color)' },
  stack: { label: 'Stack', icon: Layers, color: 'var(--st-color)' },
  queue: { label: 'Queue', icon: GitCommitHorizontal, color: 'var(--qu-color)' },
}

export default function Sidebar({ lessons, completed = [] }) {
  const { lessonId } = useParams()
  const navigate = useNavigate()
  const [open, setOpen] = useState({ linked_list: true, stack: true, queue: true })

  const toggle = (topic) => setOpen(p => ({ ...p, [topic]: !p[topic] }))

  return (
    <aside className="sidebar">
      <div className="sidebar-header">Lessons</div>
      {lessons ? (
        Object.entries(TOPIC_META).map(([topic, meta]) => {
          const Icon = meta.icon
          const items = lessons[topic] || []
          const doneCount = items.filter(l => completed.includes(l.id)).length
          return (
            <div key={topic} className="sidebar-section">
              <button
                className="section-header"
                onClick={() => toggle(topic)}
                style={{ '--topic-color': meta.color }}
              >
                <div className="section-title">
                  <Icon size={14} style={{ color: meta.color }} />
                  <span>{meta.label}</span>
                </div>
                <div className="section-right">
                  <span className="section-count">{doneCount}/{items.length}</span>
                  {open[topic] ? <ChevronDown size={13} /> : <ChevronRight size={13} />}
                </div>
              </button>
              {open[topic] && (
                <ul className="lesson-list">
                  {items.map(lesson => {
                    const done = completed.includes(lesson.id)
                    const active = lesson.id === lessonId
                    return (
                      <li key={lesson.id}>
                        <button
                          className={`lesson-item ${active ? 'active' : ''} ${done ? 'done' : ''}`}
                          onClick={() => navigate(`/learn/${topic}/${lesson.id}`)}
                          style={{ '--topic-color': meta.color }}
                        >
                          <span className="lesson-status">
                            {done
                              ? <CheckCircle2 size={13} style={{ color: 'var(--success)' }} />
                              : <Circle size={13} style={{ color: 'var(--text-muted)' }} />
                            }
                          </span>
                          <span className="lesson-title">{lesson.title}</span>
                        </button>
                      </li>
                    )
                  })}
                </ul>
              )}
            </div>
          )
        })
      ) : (
        <div className="sidebar-loading">Loading lessons...</div>
      )}
    </aside>
  )
}
