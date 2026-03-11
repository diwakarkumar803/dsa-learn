import React from 'react'
import './QueueViz.css'

export default function QueueViz({ items }) {
  if (!items || items.length === 0) {
    return (
      <div className="qu-viz">
        <div className="qu-title">Queue — empty</div>
        <div className="qu-row empty">
          <div className="qu-empty-msg">Queue is empty</div>
        </div>
      </div>
    )
  }

  return (
    <div className="qu-viz">
      <div className="qu-title">Queue — {items.length} item{items.length !== 1 ? 's' : ''}</div>
      <div className="qu-labels">
        <span className="qu-label front">FRONT (dequeue)</span>
        <span className="qu-label rear">REAR (enqueue)</span>
      </div>
      <div className="qu-row">
        <div className="qu-open-bracket">[</div>
        {items.map((val, i) => {
          const isFront = i === 0
          const isRear = i === items.length - 1
          return (
            <React.Fragment key={`${val}-${i}`}>
              <div className={`qu-node ${isFront ? 'front' : ''} ${isRear ? 'rear' : ''}`}>
                <div className="qu-node-val">{String(val)}</div>
              </div>
              {i < items.length - 1 && (
                <svg className="qu-sep" viewBox="0 0 8 30" fill="none">
                  <line x1="4" y1="0" x2="4" y2="30" stroke="var(--border-light)" strokeWidth="1" />
                </svg>
              )}
            </React.Fragment>
          )
        })}
        <div className="qu-open-bracket">]</div>
      </div>
      <div className="qu-arrows">
        <span className="qu-arrow-label">⟵ dequeue</span>
        <span className="qu-arrow-label">enqueue ⟶</span>
      </div>
      <div className="qu-legend">
        <span className="legend-tag fifo">FIFO — First In, First Out</span>
      </div>
    </div>
  )
}
