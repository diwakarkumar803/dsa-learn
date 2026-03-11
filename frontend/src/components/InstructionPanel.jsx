import React, { useState } from 'react'
import { Lightbulb, ChevronDown, ChevronUp } from 'lucide-react'
import './InstructionPanel.css'

function SimpleMarkdown({ text }) {
  const lines = text.split('\n')
  const elements = []
  let i = 0
  let inCode = false
  let codeLines = []

  const processInline = (str) => {
    const parts = []
    let remaining = str
    let key = 0
    while (remaining.length > 0) {
      const boldMatch = remaining.match(/^(.*?)\*\*(.*?)\*\*(.*)$/)
      const codeMatch = remaining.match(/^(.*?)`([^`]+)`(.*)$/)
      if (boldMatch && (!codeMatch || boldMatch[0].indexOf('**') < boldMatch[0].indexOf('`'))) {
        if (boldMatch[1]) parts.push(boldMatch[1])
        parts.push(<strong key={key++}>{boldMatch[2]}</strong>)
        remaining = boldMatch[3]
      } else if (codeMatch) {
        if (codeMatch[1]) parts.push(codeMatch[1])
        parts.push(<code key={key++}>{codeMatch[2]}</code>)
        remaining = codeMatch[3]
      } else {
        parts.push(remaining)
        break
      }
    }
    return parts
  }

  while (i < lines.length) {
    const line = lines[i]
    if (line.startsWith('```')) {
      if (!inCode) {
        inCode = true
        codeLines = []
      } else {
        inCode = false
        elements.push(<pre key={i}><code>{codeLines.join('\n')}</code></pre>)
        codeLines = []
      }
      i++
      continue
    }
    if (inCode) {
      codeLines.push(line)
      i++
      continue
    }
    if (line.startsWith('## ')) {
      elements.push(<h2 key={i}>{line.slice(3)}</h2>)
    } else if (line.startsWith('### ')) {
      elements.push(<h3 key={i}>{line.slice(4)}</h3>)
    } else if (line.startsWith('- ')) {
      const items = []
      while (i < lines.length && lines[i].startsWith('- ')) {
        items.push(<li key={i}>{processInline(lines[i].slice(2))}</li>)
        i++
      }
      elements.push(<ul key={`ul-${i}`}>{items}</ul>)
      continue
    } else if (line.trim()) {
      elements.push(<p key={i}>{processInline(line)}</p>)
    }
    i++
  }
  return <div className="markdown">{elements}</div>
}

export default function InstructionPanel({ instructions, hints = [] }) {
  const [collapsed, setCollapsed] = useState(false)
  const [hintIdx, setHintIdx] = useState(-1)
  const [tab, setTab] = useState('instructions')

  return (
    <div className={`instruction-panel ${collapsed ? 'collapsed' : ''}`}>
      <div className="instruction-header" onClick={() => setCollapsed(p => !p)}>
        <div className="instruction-tabs" onClick={e => e.stopPropagation()}>
          <button
            className={`itab ${tab === 'instructions' ? 'active' : ''}`}
            onClick={() => { setTab('instructions'); setCollapsed(false) }}
          >
            Instructions
          </button>
          {hints.length > 0 && (
            <button
              className={`itab ${tab === 'hints' ? 'active' : ''}`}
              onClick={() => { setTab('hints'); setCollapsed(false) }}
            >
              <Lightbulb size={12} /> Hints
            </button>
          )}
        </div>
        <button className="collapse-btn">
          {collapsed ? <ChevronDown size={14} /> : <ChevronUp size={14} />}
        </button>
      </div>
      {!collapsed && (
        <div className="instruction-body">
          {tab === 'instructions' && <SimpleMarkdown text={instructions} />}
          {tab === 'hints' && (
            <div className="hints-area">
              {hintIdx < 0 && (
                <p className="hint-prompt">Stuck? Reveal hints one at a time.</p>
              )}
              {hints.slice(0, hintIdx + 1).map((h, i) => (
                <div key={i} className="hint-item">
                  <span className="hint-num">Hint {i + 1}</span>
                  <span>{h}</span>
                </div>
              ))}
              {hintIdx < hints.length - 1 && (
                <button className="show-hint-btn" onClick={() => setHintIdx(p => p + 1)}>
                  <Lightbulb size={13} /> Show hint {hintIdx + 2}
                </button>
              )}
              {hintIdx === hints.length - 1 && (
                <p className="hints-exhausted">All hints shown!</p>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  )
}
