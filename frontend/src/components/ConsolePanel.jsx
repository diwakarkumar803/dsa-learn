import React, { useRef, useEffect, useState } from 'react'
import { Terminal, Trash2, ChevronDown, ChevronUp } from 'lucide-react'
import './ConsolePanel.css'

export default function ConsolePanel({ result, running }) {
  const [collapsed, setCollapsed] = useState(false)
  const [cleared, setCleared] = useState(false)
  const outputRef = useRef(null)

  useEffect(() => {
    if (result) {
      setCleared(false)
      if (outputRef.current) {
        outputRef.current.scrollTop = outputRef.current.scrollHeight
      }
    }
  }, [result])

  const showResult = result && !cleared

  return (
    <div className={`console-panel ${collapsed ? 'collapsed' : ''}`}>
      <div className="console-header" onClick={() => setCollapsed(p => !p)}>
        <div className="console-title">
          <Terminal size={13} />
          <span>Console</span>
          {running && <span className="console-running">running...</span>}
          {showResult && result.exit_code !== 0 && !result.timed_out && (
            <span className="console-exit-code">exit {result.exit_code}</span>
          )}
          {showResult && result.timed_out && (
            <span className="console-timeout">timed out</span>
          )}
        </div>
        <div className="console-actions" onClick={e => e.stopPropagation()}>
          {result && (
            <button className="console-btn" onClick={() => setCleared(true)} title="Clear">
              <Trash2 size={13} />
            </button>
          )}
          <button className="console-btn collapse-btn" onClick={() => setCollapsed(p => !p)}>
            {collapsed ? <ChevronUp size={13} /> : <ChevronDown size={13} />}
          </button>
        </div>
      </div>
      {!collapsed && (
        <div className="console-body" ref={outputRef}>
          {running && (
            <div className="console-line console-muted">Running your code...</div>
          )}
          {showResult && (
            <>
              {result.stdout && (
                <pre className="console-stdout">{result.stdout}</pre>
              )}
              {result.stderr && (
                <pre className="console-stderr">{result.stderr}</pre>
              )}
              {result.timed_out && (
                <div className="console-line console-warning">
                  ⏱ Execution timed out after 5 seconds.
                </div>
              )}
              {!result.stdout && !result.stderr && !result.timed_out && (
                <div className="console-line console-muted">(no output)</div>
              )}
            </>
          )}
          {!showResult && !running && (
            <div className="console-line console-muted">Press "Run Code" or Ctrl+Enter to execute.</div>
          )}
        </div>
      )}
    </div>
  )
}
