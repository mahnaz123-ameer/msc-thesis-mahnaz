import React, { useState, useEffect, useRef } from 'react'
import { stage4Overview, stage4Functions, stage4Run, stage4Status } from '../api'

const TOOLS = ['any', 'chatgpt', 'claude', 'gemini']
const TOOL_NAME = { any: 'Any tool', chatgpt: 'ChatGPT', claude: 'Claude', gemini: 'Gemini' }
const n = (x) => (x ?? 0).toLocaleString()
const p = (x) => (x === null || x === undefined ? '–' : `${x}%`)
const STATUS = {
  full:      { label: 'Fully covered', cls: 'badge-green',  help: 'Every line and every branch of the body ran.' },
  partial:   { label: 'Partly covered', cls: 'badge-yellow', help: 'Some lines or branches never ran.' },
  uncovered: { label: 'Not covered',   cls: 'badge-red',    help: 'No line of the body ran.' },
  empty:     { label: 'No statements', cls: 'badge-blue',   help: 'The body has no executable statement.' },
}
// line states in the code view: colour + glyph, so the state never depends on colour alone
const LINE = {
  covered: { glyph: '✓', bar: 'bg-green-500',  row: '',                 label: 'covered' },
  partial: { glyph: '◐', bar: 'bg-yellow-400', row: 'bg-yellow-900/30', label: 'partly covered: a branch from this line never ran' },
  missing: { glyph: '✗', bar: 'bg-red-500',    row: 'bg-red-900/30',    label: 'never executed' },
}

function Tile({ label, value, sub }) {
  return (
    <div className="card">
      <div className="text-xs text-slate-500">{label}</div>
      <div className="text-2xl font-bold text-white tabular-nums">{value}</div>
      {sub && <div className="text-xs text-slate-400 mt-1">{sub}</div>}
    </div>
  )
}

// single-value meter: track + fill, the number beside it in text colour
function Meter({ value, title }) {
  const v = value ?? 0
  return (
    <div className="flex items-center gap-2 justify-end" title={title}>
      <div className="w-20 h-1.5 rounded-full bg-slate-800 overflow-hidden hidden sm:block">
        <div className="h-full rounded-full bg-primary" style={{ width: `${value === null || value === undefined ? 0 : v}%` }} />
      </div>
      <span className="tabular-nums w-14 text-right">{p(value)}</span>
    </div>
  )
}

function ToolPicker({ tool, setTool }) {
  return (
    <div className="inline-flex rounded-lg border border-border overflow-hidden text-xs">
      {TOOLS.map(t => (
        <button key={t} onClick={() => setTool(t)}
          className={`px-3 py-1.5 transition-colors ${tool === t ? 'bg-primary text-white font-medium' : 'text-slate-400 hover:text-slate-200 hover:bg-slate-800'}`}
          style={tool === t ? { color: '#fff' } : undefined}>
          {TOOL_NAME[t]}
        </button>
      ))}
    </div>
  )
}

function ToolTable({ rows }) {
  return (
    <div className="card overflow-x-auto">
      <h3 className="text-sm font-semibold text-white mb-1">Per tool</h3>
      <p className="text-xs text-slate-400 mb-3">
        Over the bodies of the functions under test. <b>Suite</b>: covered by any test of the tool's pruned suite.
        {' '}<b>Own</b>: covered by the function's own test module only. <b>Any tool</b>: lines no tool's suite reaches are the true gaps.
      </p>
      <table className="w-full text-sm">
        <thead>
          <tr className="text-xs text-slate-500 text-left border-b border-border">
            <th className="py-2 pr-3 font-medium">Tool</th>
            <th className="py-2 px-3 font-medium text-right">Functions</th>
            <th className="py-2 px-3 font-medium text-right">Lines · suite</th>
            <th className="py-2 px-3 font-medium text-right">Branches · suite</th>
            <th className="py-2 px-3 font-medium text-right">Lines · own</th>
            <th className="py-2 px-3 font-medium text-right">Branches · own</th>
            <th className="py-2 px-3 font-medium text-right">Full / partial / none</th>
            <th className="py-2 px-3 font-medium text-right">Missed lines</th>
            <th className="py-2 pl-3 font-medium text-right">Missed branches</th>
          </tr>
        </thead>
        <tbody>
          {rows.map(r => (
            <tr key={r.tool} className={`border-b border-border/60 ${r.tool === 'any' ? 'font-semibold text-white' : 'text-slate-300'}`}>
              <td className="py-2 pr-3">{TOOL_NAME[r.tool]}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.functions)}</td>
              <td className="py-2 px-3"><Meter value={r.line_pct} /></td>
              <td className="py-2 px-3"><Meter value={r.branch_pct} /></td>
              <td className="py-2 px-3 text-right tabular-nums">{r.tool === 'any' ? '–' : p(r.own_line_pct)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{r.tool === 'any' ? '–' : p(r.own_branch_pct)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.full)} / {n(r.partial)} / {n(r.uncovered)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.missing_lines)}</td>
              <td className="py-2 pl-3 text-right tabular-nums">{n(r.missing_branches)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function ProjectTable({ tree, tool, onPick }) {
  const [open, setOpen] = useState(null)
  return (
    <div className="card overflow-x-auto">
      <h3 className="text-sm font-semibold text-white mb-1">Per project · {TOOL_NAME[tool]}</h3>
      <p className="text-xs text-slate-400 mb-3">Click a project to see its files; "Show gaps" filters the browser below.</p>
      <table className="w-full text-sm">
        <thead>
          <tr className="text-xs text-slate-500 text-left border-b border-border">
            <th className="py-2 pr-3 font-medium">Project / file</th>
            <th className="py-2 px-3 font-medium text-right">Functions</th>
            <th className="py-2 px-3 font-medium text-right">Lines</th>
            <th className="py-2 px-3 font-medium text-right">Branches</th>
            <th className="py-2 px-3 font-medium text-right">With gaps</th>
            <th className="py-2 px-3 font-medium text-right">Missed lines</th>
            <th className="py-2 px-3 font-medium text-right">Missed branches</th>
            <th className="py-2 pl-3"></th>
          </tr>
        </thead>
        <tbody>
          {tree.map(pr => {
            const s = pr.summary[tool]
            const isOpen = open === pr.project
            return (
              <React.Fragment key={pr.project}>
                <tr className="border-b border-border/60 text-slate-300 cursor-pointer hover:bg-slate-800/40"
                  onClick={() => setOpen(isOpen ? null : pr.project)}>
                  <td className="py-2 pr-3">
                    <span className="text-slate-500 mr-1">{isOpen ? '▾' : '▸'}</span>
                    {pr.name} <span className="text-xs text-slate-500">{pr.kind}</span>
                  </td>
                  <td className="py-2 px-3 text-right tabular-nums">{n(s.functions)}</td>
                  <td className="py-2 px-3"><Meter value={s.line_pct} /></td>
                  <td className="py-2 px-3"><Meter value={s.branch_pct} /></td>
                  <td className="py-2 px-3 text-right tabular-nums">{n(s.partial + s.uncovered)}</td>
                  <td className="py-2 px-3 text-right tabular-nums">{n(s.missing_lines)}</td>
                  <td className="py-2 px-3 text-right tabular-nums">{n(s.missing_branches)}</td>
                  <td className="py-2 pl-3 text-right">
                    <button className="btn-secondary !py-0.5 !px-2 text-xs"
                      onClick={e => { e.stopPropagation(); onPick(pr.project, '') }}>Show gaps</button>
                  </td>
                </tr>
                {isOpen && pr.files.map(fl => {
                  const fs = fl.summary[tool]
                  const whole = fl.whole_file[tool]
                  return (
                    <tr key={fl.file} className="border-b border-border/40 text-slate-400 text-xs">
                      <td className="py-1.5 pr-3 pl-6 font-mono break-all"
                        title={whole ? `whole file incl. module-level code: ${p(whole.line_pct)} lines, ${p(whole.branch_pct)} branches` : ''}>
                        {fl.file}
                      </td>
                      <td className="py-1.5 px-3 text-right tabular-nums">{n(fs.functions)}</td>
                      <td className="py-1.5 px-3"><Meter value={fs.line_pct} /></td>
                      <td className="py-1.5 px-3"><Meter value={fs.branch_pct} /></td>
                      <td className="py-1.5 px-3 text-right tabular-nums">{n(fs.partial + fs.uncovered)}</td>
                      <td className="py-1.5 px-3 text-right tabular-nums">{n(fs.missing_lines)}</td>
                      <td className="py-1.5 px-3 text-right tabular-nums">{n(fs.missing_branches)}</td>
                      <td className="py-1.5 pl-3 text-right">
                        <button className="btn-secondary !py-0.5 !px-2 text-xs" onClick={() => onPick(pr.project, fl.file)}>Show gaps</button>
                      </td>
                    </tr>
                  )
                })}
              </React.Fragment>
            )
          })}
        </tbody>
      </table>
    </div>
  )
}

// rows to draw: the signature, every gap line with CONTEXT lines around it, and
// one "… n covered lines …" row for each stretch left out
const CONTEXT = 3
function visibleRows(lines, showAll) {
  const gap = lines.map(l => l.state === 'missing' || l.state === 'partial')
  if (showAll || !gap.some(Boolean)) return lines
  const firstBody = lines.findIndex(l => l.state)
  const keep = lines.map((_, i) => i < Math.max(firstBody, 1)
    || gap.slice(Math.max(0, i - CONTEXT), i + CONTEXT + 1).some(Boolean))
  const rows = []
  for (let i = 0; i < lines.length; i++) {
    if (keep[i]) { rows.push(lines[i]); continue }
    let j = i
    while (j < lines.length && !keep[j]) j++
    rows.push({ n: `skip-${i}`, skip: j - i })
    i = j - 1
  }
  return rows
}

function FunctionCard({ f, tool }) {
  const [showAll, setShowAll] = useState(false)
  const c = f.coverage
  const rows = visibleRows(f.lines, showAll)
  const hidden = rows.length !== f.lines.length
  const st = STATUS[c.status] || STATUS.partial
  const tm = c.test_module
  return (
    <div className="card !p-4 space-y-2">
      <div className="flex flex-wrap items-center gap-2 text-xs">
        <span className={st.cls} title={st.help}>{st.label}</span>
        <span className="font-mono text-slate-200">{f.function}</span>
        <span className="font-mono text-slate-500 break-all">{f.path}:{f.def_line}</span>
        <span className="ml-auto text-slate-400 tabular-nums">
          lines {c.covered}/{c.statements} ({p(c.line_pct)}) · branches {c.branches_covered}/{c.branches} ({p(c.branch_pct)})
        </span>
      </div>
      <div className="flex flex-wrap gap-x-4 gap-y-1 text-[11px] text-slate-500">
        {Object.entries(f.by_tool).map(([t, b]) => (
          <span key={t} className={t === tool ? 'text-slate-300' : ''}>
            {TOOL_NAME[t]}: {p(b.line_pct)} lines · {p(b.branch_pct)} branches
          </span>
        ))}
        {tool !== 'any' && (
          <span>
            own test module: {tm ? `${tm.status}${Object.keys(tm.outcomes).length
              ? ' · ' + Object.entries(tm.outcomes).map(([k, v]) => `${v} ${k}`).join(', ') : ''}` : 'none'}
            {c.own && ` · own coverage ${p(c.own.line_pct)} lines, ${p(c.own.branch_pct)} branches`}
          </span>
        )}
        {f.level && <span>{f.level} · complexity {f.complexity}</span>}
      </div>

      <div className="rounded-lg border border-border bg-surface overflow-auto max-h-96">
        <pre className="text-xs font-mono leading-5">
          {rows.map(l => {
            if (l.skip) return (
              <div key={l.n} className="flex text-slate-500 bg-slate-800/40 select-none">
                <span className="w-1 shrink-0" /><span className="w-14 shrink-0" />
                <span className="italic">… {l.skip} line{l.skip > 1 ? 's' : ''} without gaps …</span>
              </div>
            )
            const s = l.state && LINE[l.state]
            return (
              <div key={l.n} className={`flex ${s ? s.row : ''}`}
                title={s ? `line ${l.n}: ${s.label}${l.indirect ? ' (only by tests of other functions)' : ''}` : undefined}>
                <span className={`w-1 shrink-0 ${s ? s.bar : ''}`} />
                <span className="w-10 shrink-0 text-right pr-2 text-slate-600 select-none tabular-nums">{l.n}</span>
                <span className="w-4 shrink-0 text-center text-slate-500 select-none">
                  {s ? (l.indirect ? '↗' : s.glyph) : ''}
                </span>
                <span className={`pr-3 whitespace-pre ${l.state === 'missing' ? 'text-white' : 'text-slate-300'}`}>{l.text || ' '}
                  {l.folded > 0 && <span className="text-slate-500 italic"> … docstring, {l.folded} more line{l.folded > 1 ? 's' : ''}</span>}
                </span>
              </div>
            )
          })}
        </pre>
      </div>

      {(hidden || showAll) && (
        <button className="text-[11px] text-slate-400 hover:text-slate-200 underline" onClick={() => setShowAll(!showAll)}>
          {showAll ? 'Show only the gaps' : 'Show the whole function'}
        </button>
      )}
      {f.missing_branches.length > 0 && (
        <div className="text-[11px] text-slate-400">
          <span className="text-slate-500">Branches never taken: </span>
          <span className="font-mono">
            {f.missing_branches.map(b => `${b.from} → ${b.to === null ? 'exit' : b.to}`).join('   ')}
          </span>
        </div>
      )}
    </div>
  )
}

function GapBrowser({ tool, tree, project, setProject, file, setFile }) {
  const [status, setStatus] = useState('gaps')
  const [sort, setSort]     = useState('gap')
  const [q, setQ]           = useState('')
  const [offset, setOffset] = useState(0)
  const [data, setData]     = useState(null)
  const [err, setErr]       = useState('')
  const limit = 10
  const files = tree.find(t => t.project === project)?.files || []

  useEffect(() => { setOffset(0) }, [tool, project, file, status, sort, q])
  useEffect(() => {
    setData(null); setErr('')
    const h = setTimeout(() => {
      stage4Functions({ tool, project: project || undefined, file: file || undefined, status, sort,
        q: q || undefined, offset, limit })
        .then(r => setData(r.data)).catch(e => setErr(e.response?.data?.detail || e.message))
    }, q ? 250 : 0)
    return () => clearTimeout(h)
  }, [tool, project, file, status, sort, q, offset])

  return (
    <div className="space-y-3" id="gap-browser">
      <div className="card space-y-3">
        <div>
          <h3 className="text-sm font-semibold text-white">Coverage gaps · {TOOL_NAME[tool]}</h3>
          <p className="text-xs text-slate-400 mt-0.5">
            Each function under test with the lines and branches its suite never runs.
            Legend: <span className="text-slate-300">✓ covered</span> ·{' '}
            <span className="text-slate-300">◐ partly covered (a branch from the line never ran)</span> ·{' '}
            <span className="text-slate-300">✗ never executed</span>
            {tool !== 'any' && <> · <span className="text-slate-300">↗ covered only by tests of other functions</span></>}.
          </p>
        </div>
        <div className="grid grid-cols-2 md:grid-cols-5 gap-2">
          <select className="select" value={project} onChange={e => { setProject(e.target.value); setFile('') }}>
            <option value="">All projects</option>
            {tree.map(t => <option key={t.project} value={t.project}>{t.name}</option>)}
          </select>
          <select className="select" value={file} onChange={e => setFile(e.target.value)} disabled={!project}>
            <option value="">All files</option>
            {files.map(f => <option key={f.file} value={f.file}>{f.file}</option>)}
          </select>
          <select className="select" value={status} onChange={e => setStatus(e.target.value)}>
            <option value="gaps">With gaps</option>
            <option value="uncovered">Not covered</option>
            <option value="partial">Partly covered</option>
            <option value="full">Fully covered</option>
            <option value="all">All functions</option>
          </select>
          <select className="select" value={sort} onChange={e => setSort(e.target.value)}>
            <option value="gap">Largest gap first</option>
            <option value="coverage">Lowest coverage first</option>
            <option value="name">By name</option>
          </select>
          <input className="input" placeholder="Function name…" value={q} onChange={e => setQ(e.target.value)} />
        </div>
      </div>

      {err && <div className="card text-sm text-red-300">{err}</div>}
      {!data && !err && <div className="text-sm text-slate-400">Loading functions…</div>}
      {data && (
        <>
          <div className="flex items-center justify-between text-xs text-slate-400">
            <span>{data.total === 0 ? 'No functions match these filters.'
              : `Functions ${offset + 1}–${Math.min(offset + limit, data.total)} of ${n(data.total)}`}</span>
            <div className="flex gap-2">
              <button className="btn-secondary !py-1 !px-3 text-xs" disabled={offset === 0}
                onClick={() => setOffset(Math.max(0, offset - limit))}>Previous</button>
              <button className="btn-secondary !py-1 !px-3 text-xs" disabled={offset + limit >= data.total}
                onClick={() => setOffset(offset + limit)}>Next</button>
            </div>
          </div>
          {data.functions.map(f => <FunctionCard key={f.id} f={f} tool={tool} />)}
        </>
      )}
    </div>
  )
}

export default function Stage4() {
  const [data, setData]       = useState(null)
  const [err, setErr]         = useState('')
  const [status, setStatus]   = useState(null)
  const [tool, setTool]       = useState('any')
  const [project, setProject] = useState('')
  const [file, setFile]       = useState('')
  const timer = useRef(null)

  const load = () => { setErr(''); stage4Overview().then(r => setData(r.data)).catch(e => setErr(e.response?.data?.detail || e.message)) }

  const poll = () => {
    stage4Status().then(r => {
      setStatus(r.data)
      if (r.data.running) timer.current = setTimeout(poll, 3000)
      else if (r.data.finished) {
        if (r.data.returncode !== 0) setErr(`coverage_gaps.py failed:\n${r.data.log.slice(-10).join('\n')}`)
        load()
      }
    }).catch(e => setErr(e.message))
  }

  useEffect(() => {
    load()
    stage4Status().then(r => { setStatus(r.data); if (r.data.running) poll() }).catch(() => {})
    return () => clearTimeout(timer.current)
  }, [])

  const run = async () => {
    setErr('')
    try { await stage4Run(); poll() }
    catch (e) { setErr(e.response?.data?.detail || e.message) }
  }

  const pick = (pr, fl) => {
    setProject(pr); setFile(fl)
    document.getElementById('gap-browser')?.scrollIntoView({ behavior: 'smooth' })
  }

  const running = status?.running
  const header = (
    <div className="flex flex-wrap items-end justify-between gap-3">
      <div>
        <h2 className="text-lg font-semibold text-white">Stage 4 · Coverage Gap Analysis</h2>
        <p className="text-xs text-slate-400 mt-0.5">
          Every module of the pruned suite (stage3/pruned_tests/) is run with pytest-cov and branch coverage.
          The report shows which lines and branches of the functions under test no test executes.
          {data && <> Last run {data.generated_at} {data.from_cache ? '(report built from stage4/coverage_cache/).'
            : `(${Math.max(1, Math.round(data.runtime_seconds / 60))} min).`}</>}
        </p>
      </div>
      <button onClick={run} disabled={running} className="btn-primary text-xs">
        {running ? 'Running Stage 4…' : 'Run Stage 4'}
      </button>
    </div>
  )
  const progress = running && status.log.length > 0 && (
    <div className="card text-xs font-mono text-slate-400 whitespace-pre-wrap">{status.log.slice(-3).join('\n')}</div>
  )

  if (err && !data) return <div className="space-y-4">{header}{progress}<div className="card text-red-300 text-sm whitespace-pre-wrap">{err}</div></div>
  if (!data) return <div className="space-y-4">{header}{progress}<div className="text-slate-400 text-sm">Loading Stage 4…</div></div>

  const t = data.per_tool.find(r => r.tool === tool) || data.totals
  const runs = data.per_tool.find(r => r.tool === tool)?.runs

  return (
    <div className="space-y-4">
      {header}
      {progress}
      {err && <div className="card text-red-300 text-sm whitespace-pre-wrap">{err}</div>}

      <div className="flex flex-wrap items-center justify-between gap-2">
        <ToolPicker tool={tool} setTool={setTool} />
        {runs && (
          <span className="text-xs text-slate-500">
            {n(runs.modules)} test modules run · {Object.entries(runs.status).map(([k, v]) => `${n(v)} ${k}`).join(', ')}
            {runs.tests && ` · tests: ${Object.entries(runs.tests).map(([k, v]) => `${n(v)} ${k}`).join(', ')}`}
          </span>
        )}
      </div>

      <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
        <Tile label="Line coverage" value={p(t.line_pct)} sub={`${n(t.covered)} of ${n(t.statements)} statements`} />
        <Tile label="Branch coverage" value={p(t.branch_pct)} sub={`${n(t.branches_covered)} of ${n(t.branches)} branches`} />
        <Tile label="Fully covered functions" value={n(t.full)} sub={`of ${n(t.functions)} functions under test`} />
        <Tile label="Functions with gaps" value={n(t.partial + t.uncovered)} sub={`${n(t.partial)} partly · ${n(t.uncovered)} not at all`} />
        <Tile label="Never executed" value={n(t.missing_lines)} sub={`lines · ${n(t.missing_branches)} branches never taken`} />
      </div>

      <ToolTable rows={data.per_tool} />

      <div className="grid md:grid-cols-2 gap-4">
        {['domain', 'library'].map(k => {
          const r = data.per_kind.find(x => x.tool === tool && x.kind === k)
          if (!r) return null
          return (
            <div key={k} className="card">
              <h3 className="text-sm font-semibold text-white mb-2">
                {k === 'domain' ? 'Domain projects' : 'Open-source libraries'} · {TOOL_NAME[tool]}
              </h3>
              <ul className="text-sm text-slate-300 space-y-1">
                <li className="flex justify-between"><span>Functions</span><span className="tabular-nums">{n(r.functions)}</span></li>
                <li className="flex justify-between"><span>Line coverage</span><Meter value={r.line_pct} /></li>
                <li className="flex justify-between"><span>Branch coverage</span><Meter value={r.branch_pct} /></li>
                <li className="flex justify-between"><span>Full / partial / none</span>
                  <span className="tabular-nums">{n(r.full)} / {n(r.partial)} / {n(r.uncovered)}</span></li>
              </ul>
            </div>
          )
        })}
      </div>

      <ProjectTable tree={data.tree} tool={tool} onPick={pick} />

      <GapBrowser tool={tool} tree={data.tree} project={project} setProject={setProject} file={file} setFile={setFile} />

      {data.modules_not_ok_count > 0 && (
        <details className="card text-xs text-slate-400">
          <summary className="cursor-pointer text-slate-300">
            {n(data.modules_not_ok_count)} test modules did not run normally (their functions count as not covered by them)
          </summary>
          <ul className="mt-2 space-y-0.5 font-mono">
            {data.modules_not_ok.map(m => (
              <li key={m.tool + m.module}>{m.status.padEnd(14)} {m.tool}/{m.module}</li>
            ))}
          </ul>
        </details>
      )}
    </div>
  )
}
