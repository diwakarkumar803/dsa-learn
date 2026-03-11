import React from 'react'
import './StackViz.css'

export default function StackViz({ items }) {
  if (!items || items.length === 0) {
    return (
      <div className="st-viz">
        <div className="st-title">Stack — empty</div>
        <div className="st-container">
          <div className="st-empty-msg">Stack is empty</div>
          <div className="st-base" />
        </div>
      </div>
    )
  }

  const reversed = [...items].reverse()

  return (
    <div className="st-viz">
      <div className="st-title">Stack — {items.length} item{items.length !== 1 ? 's' : ''}</div>
      <div className="st-container">
        {reversed.map((val, i) => {
          const isTop = i === 0
          return (
            <div
              key={`${val}-${i}`}
              className={`st-node ${isTop ? 'top' : ''}`}
              style={{ animationDelay: `${i * 0.05}s` }}
            >
              <div className="st-node-val">{String(val)}</div>
              {isTop && <span className="st-top-label">← TOP</span>}
            </div>
          )
        })}
        <div className="st-base" />
      </div>
      <div className="st-legend">
        <span className="legend-tag lifo">LIFO — Last In, First Out</span>
        <span className="legend-tag op">push → top | pop ← top</span>
      </div>
    </div>
  )
}
