import React, { useState, useEffect } from 'react'
import { stage2Overview, stage2Groups, stage2Run } from '../api'

const TOOL_NAME = { chatgpt: 'ChatGPT', claude: 'Claude', gemini: 'Gemini', ALL: 'All tools' }
const n = (x) => (x ?? 0).toLocaleString()

function Tile({ label, value, sub }) {
  return (
    <div className="card">
      <div className="text-xs text-slate-500">{label}</div>
      <div className="text-2xl font-bold text-white">{value}</div>
      {sub && <div className="text-xs text-slate-400 mt-1">{sub}</div>}
    </div>
  )
}

function ToolTable({ rows }) {
  return (
    <div className="card overflow-x-auto">
      <h3 className="text-sm font-semibold text-white mb-1">Redundancy per tool</h3>
      <p className="text-xs text-slate-400 mb-3">
        Each level matches more loosely than the one before it. Only <b className="text-slate-200">L2 semantic</b> duplicates are removed.
      </p>
      <table className="w-full text-sm">
        <thead>
          <tr className="text-xs text-slate-500 text-left border-b border-border">
            <th className="py-2 pr-3 font-medium">Tool</th>
            <th className="py-2 px-3 font-medium text-right">Tests</th>
            <th className="py-2 px-3 font-medium text-right" title="Identical code, apart from comments, formatting and test name">L1 exact</th>
            <th className="py-2 px-3 font-medium text-right" title="Same code once variable names, temporaries and comparison order are normalized">L2 semantic · removed</th>
            <th className="py-2 px-3 font-medium text-right">Kept</th>
            <th className="py-2 px-3 font-medium text-right">Reduction</th>
            <th className="py-2 pl-3 font-medium text-right" title="Same shape when every literal value is ignored. Merges different inputs, so not used for pruning">L3 structural · reference only</th>
          </tr>
        </thead>
        <tbody>
          {rows.map(r => (
            <tr key={r.tool} className={`border-b border-border/60 ${r.tool === 'ALL' ? 'font-semibold text-white' : 'text-slate-300'}`}>
              <td className="py-2 pr-3">{TOOL_NAME[r.tool] || r.tool}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.tests)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.exact_dup_L1)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.removed)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.kept)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{r.reduction_pct}%</td>
              <td className="py-2 pl-3 text-right tabular-nums text-slate-400">
                {n(r.structural_L3_reference_only)} ({r.L3_reduction_pct_reference_only}%)
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function ProjectTable({ rows, tool }) {
  const shown = rows.filter(r => !tool || r.tool === tool)
  return (
    <div className="card overflow-x-auto">
      <h3 className="text-sm font-semibold text-white mb-3">Per project</h3>
      <div className="max-h-80 overflow-auto">
        <table className="w-full text-sm">
          <thead className="sticky top-0 bg-card">
            <tr className="text-xs text-slate-500 text-left border-b border-border">
              <th className="py-2 pr-3 font-medium">Tool</th>
              <th className="py-2 px-3 font-medium">Project</th>
              <th className="py-2 px-3 font-medium text-right">Tests</th>
              <th className="py-2 px-3 font-medium text-right">Removed (L2)</th>
              <th className="py-2 px-3 font-medium text-right">Reduction</th>
              <th className="py-2 pl-3 font-medium text-right">L3 reference</th>
            </tr>
          </thead>
          <tbody>
            {shown.map(r => (
              <tr key={r.tool + r.project} className="border-b border-border/60 text-slate-300">
                <td className="py-1.5 pr-3">{TOOL_NAME[r.tool]}</td>
                <td className="py-1.5 px-3 font-mono text-xs">{r.project}</td>
                <td className="py-1.5 px-3 text-right tabular-nums">{n(r.tests)}</td>
                <td className="py-1.5 px-3 text-right tabular-nums">{n(r.removed)}</td>
                <td className="py-1.5 px-3 text-right tabular-nums">{r.reduction_pct}%</td>
                <td className="py-1.5 pl-3 text-right tabular-nums text-slate-400">{r.L3_reduction_pct_reference_only}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

function Group({ g, level }) {
  return (
    <div className="card !p-4 space-y-2">
      <div className="flex flex-wrap items-center gap-2 text-xs">
        <span className="badge-blue">{TOOL_NAME[g.tool]}</span>
        <span className="font-mono text-slate-400 break-all">{g.module}</span>
        <span className="ml-auto text-slate-500">{g.size} tests in group{g.size > g.members.length ? ` (first ${g.members.length} shown)` : ''}</span>
      </div>
      <div className="grid md:grid-cols-2 gap-2">
        {g.members.map(m => {
          const removed = m.status === 'redundant' && level === 'L2'
          return (
            <div key={m.id} className={`rounded-lg border p-2 ${removed ? 'border-red-800/60 bg-red-900/10' : 'border-border bg-surface'}`}>
              <div className="flex items-center gap-2 mb-1">
                <span className={removed ? 'badge-red' : 'badge-green'}>{removed ? 'removed' : 'kept'}</span>
                <span className="font-mono text-xs text-slate-300 truncate">
                  {m.func}{m.case !== null ? ` [case ${m.case}]` : ''}
                </span>
                <span className="ml-auto text-[11px] text-slate-500">line {m.line}</span>
              </div>
              <pre className="text-xs font-mono text-slate-300 whitespace-pre-wrap max-h-64 overflow-auto">{m.code}</pre>
            </div>
          )
        })}
      </div>
    </div>
  )
}

function GroupBrowser({ projects }) {
  const [level, setLevel]     = useState('L2')
  const [tool, setTool]       = useState('')
  const [project, setProject] = useState('')
  const [offset, setOffset]   = useState(0)
  const [data, setData]       = useState(null)
  const [err, setErr]         = useState('')
  const limit = 10

  useEffect(() => { setOffset(0) }, [level, tool, project])
  useEffect(() => {
    setData(null); setErr('')
    stage2Groups({ level, tool: tool || undefined, project: project || undefined, offset, limit })
      .then(r => setData(r.data)).catch(e => setErr(e.response?.data?.detail || e.message))
  }, [level, tool, project, offset])

  return (
    <div className="space-y-3">
      <div className="card space-y-3">
        <div>
          <h3 className="text-sm font-semibold text-white">Browse matching tests</h3>
          <p className="text-xs text-slate-400 mt-0.5">
            {level === 'L2'
              ? 'Semantic duplicates: same code once names and formatting are ignored. The first test is kept and the rest are removed.'
              : 'Structure-only matches: same test shape with different input values. These are kept, because each one may cover a different edge case. Stage 3 mutation testing decides whether they are really redundant.'}
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-2">
          <select className="select" value={level} onChange={e => setLevel(e.target.value)}>
            <option value="L2">L2 semantic duplicates (removed)</option>
            <option value="L3">L3 structure only (kept, reference)</option>
          </select>
          <select className="select" value={tool} onChange={e => setTool(e.target.value)}>
            <option value="">All tools</option>
            {['chatgpt', 'claude', 'gemini'].map(t => <option key={t} value={t}>{TOOL_NAME[t]}</option>)}
          </select>
          <select className="select" value={project} onChange={e => setProject(e.target.value)}>
            <option value="">All projects</option>
            {projects.map(p => <option key={p} value={p}>{p}</option>)}
          </select>
        </div>
      </div>

      {err && <div className="card text-sm text-red-300">{err}</div>}
      {!data && !err && <div className="text-sm text-slate-400">Loading groups…</div>}
      {data && (
        <>
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>{data.total === 0 ? 'No groups match these filters.'
              : `Groups ${offset + 1}–${Math.min(offset + limit, data.total)} of ${n(data.total)}`}</span>
            <div className="flex gap-2">
              <button className="btn-secondary !py-1 !px-3 text-xs" disabled={offset === 0}
                onClick={() => setOffset(Math.max(0, offset - limit))}>Previous</button>
              <button className="btn-secondary !py-1 !px-3 text-xs" disabled={offset + limit >= data.total}
                onClick={() => setOffset(offset + limit)}>Next</button>
            </div>
          </div>
          {data.groups.map(g => <Group key={g.module + g.members[0].id} g={g} level={level} />)}
        </>
      )}
    </div>
  )
}

export default function Stage2() {
  const [data, setData]       = useState(null)
  const [err, setErr]         = useState('')
  const [running, setRunning] = useState(false)
  const [tool, setTool]       = useState('')

  const load = () => { setErr(''); stage2Overview().then(r => setData(r.data)).catch(e => setErr(e.response?.data?.detail || e.message)) }
  useEffect(() => { load() }, [])

  const run = async () => {
    setRunning(true); setErr('')
    try { setData((await stage2Run()).data) }
    catch (e) { setErr(e.response?.data?.detail || e.message) }
    setRunning(false)
  }

  const header = (
    <div className="flex flex-wrap items-end justify-between gap-3">
      <div>
        <h2 className="text-lg font-semibold text-white">Stage 2 · AST Semantic Redundancy</h2>
        <p className="text-xs text-slate-400 mt-0.5">
          Every test case is parsed into an AST and reduced to an execution-path signature. Tests with the same
          signature for the same function and tool are redundant; the first one is kept.
          {data && <> Last run {data.generated_at}.</>}
        </p>
      </div>
      <button onClick={run} disabled={running} className="btn-primary text-xs">
        {running ? 'Running Stage 2…' : 'Run Stage 2'}
      </button>
    </div>
  )

  if (err && !data) return <div className="space-y-4">{header}<div className="card text-red-300 text-sm">{err}</div></div>
  if (!data) return <div className="text-slate-400 text-sm">Loading Stage 2…</div>

  const t = data.totals
  const tools = data.per_tool.map(r => r.tool)
  const projects = [...new Set(data.per_project.map(r => r.project))].sort()
  const cross = Object.entries(data.cross_tool_overlap_L2).sort((a, b) => b[1] - a[1])
  const crossTotal = cross.reduce((s, [, v]) => s + v, 0)

  return (
    <div className="space-y-4">
      {header}
      {err && <div className="card text-red-300 text-sm">{err}</div>}

      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        <Tile label="Test cases analysed" value={n(t.tests)} sub={`${n(t.modules)} test modules · parametrize cases counted separately`} />
        <Tile label="Redundant · removed (L2)" value={n(t.removed)} sub={`${t.reduction_pct}% of the suite · ${n(t.exact_dup_L1)} exact copies`} />
        <Tile label="Kept" value={n(t.kept)} sub="pruned suite in stage2/pruned_tests/" />
        <Tile label="Structure only (L3, reference)" value={`${t.L3_reduction_pct_reference_only}%`}
          sub={`${n(t.structural_L3_reference_only)} tests share a shape but use different inputs`} />
      </div>

      <ToolTable rows={[...data.per_tool, t]} />

      <div className="grid md:grid-cols-3 gap-4">
        <div className="md:col-span-2">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-xs text-slate-500">Filter projects by tool</span>
            <select className="select !w-auto !py-1 text-xs" value={tool} onChange={e => setTool(e.target.value)}>
              <option value="">All tools</option>
              {tools.map(x => <option key={x} value={x}>{TOOL_NAME[x]}</option>)}
            </select>
          </div>
          <ProjectTable rows={data.per_project} tool={tool} />
        </div>
        <div className="card">
          <h3 className="text-sm font-semibold text-white mb-1">Cross-tool overlap</h3>
          <p className="text-xs text-slate-400 mb-3">
            Tests for the same function that have the same L2 signature in more than one tool. Reported only; each tool's suite is pruned separately.
          </p>
          <div className="text-2xl font-bold text-white mb-2">{n(crossTotal)}</div>
          <ul className="text-sm text-slate-300 space-y-1">
            {cross.map(([k, v]) => (
              <li key={k} className="flex justify-between">
                <span>{k.split(' & ').map(x => TOOL_NAME[x]).join(' & ')}</span>
                <span className="tabular-nums">{n(v)}</span>
              </li>
            ))}
          </ul>
        </div>
      </div>

      <GroupBrowser projects={projects} />
    </div>
  )
}
