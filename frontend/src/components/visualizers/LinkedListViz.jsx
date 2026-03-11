import React from 'react'
import './LinkedListViz.css'

function Node({ value, isHead, isTail }) {
  return (
    <div className="ll-node-group">
      {isHead && <span className="ll-pointer-label head">head</span>}
      <div className="ll-node">
        <div className="ll-node-val">{String(value)}</div>
        <div className="ll-node-ptr">next</div>
      </div>
      {!isTail && (
        <svg className="ll-arrow" viewBox="0 0 40 20" fill="none">
          <line x1="0" y1="10" x2="32" y2="10" stroke="var(--ll-color)" strokeWidth="1.5" />
          <polygon points="28,5 40,10 28,15" fill="var(--ll-color)" />
        </svg>
      )}
    </div>
  )
}

function NullBox() {
  return (
    <div className="ll-node-group">
      <svg className="ll-arrow" viewBox="0 0 40 20" fill="none">
        <line x1="0" y1="10" x2="32" y2="10" stroke="var(--ll-color)" strokeWidth="1.5" />
        <polygon points="28,5 40,10 28,15" fill="var(--ll-color)" />
      </svg>
      <div className="ll-null">∅ None</div>
    </div>
  )
}

export default function LinkedListViz({ nodes }) {
  if (!nodes || nodes.length === 0) return null

  return (
    <div className="ll-viz">
      <div className="ll-title">Linked List — {nodes.length} node{nodes.length !== 1 ? 's' : ''}</div>
      <div className="ll-row">
        {nodes.map((val, i) => (
          <Node
            key={i}
            value={val}
            isHead={i === 0}
            isTail={i === nodes.length - 1}
          />
        ))}
        <NullBox />
      </div>
      <div className="ll-legend">
        <div className="ll-legend-item">
          <div className="ll-legend-box" />
          <span>Node (value + next pointer)</span>
        </div>
        <div className="ll-legend-item">
          <div className="ll-legend-null" />
          <span>None (end of list)</span>
        </div>
      </div>
    </div>
  )
}
