import React from 'react'
import LinkedListViz from './visualizers/LinkedListViz'
import StackViz from './visualizers/StackViz'
import QueueViz from './visualizers/QueueViz'
import './VisualizationPanel.css'

export default function VisualizationPanel({ vizData, topic }) {
  const hasData = vizData && (
    (vizData.nodes && vizData.nodes.length > 0) ||
    (vizData.items && vizData.items.length > 0)
  )

  return (
    <div className="viz-panel">
      {!vizData && (
        <div className="viz-empty">
          <div className="viz-empty-icon">
            {topic === 'linked_list' ? '⟶' : topic === 'stack' ? '▤' : '⇒'}
          </div>
          <p>Run your code to see the visualization</p>
        </div>
      )}

      {vizData && !hasData && (
        <div className="viz-empty">
          <p className="viz-hint">
            {vizData.error
              ? `Visualization error: ${vizData.error}`
              : 'No data structure found in your code yet.'}
          </p>
          <p className="viz-sub">Make sure you create and populate your data structure.</p>
        </div>
      )}

      {hasData && (
        <div className="viz-content">
          {vizData.type === 'linked_list' && <LinkedListViz nodes={vizData.nodes} />}
          {vizData.type === 'stack' && <StackViz items={vizData.items} />}
          {vizData.type === 'queue' && <QueueViz items={vizData.items} />}
        </div>
      )}
    </div>
  )
}
