import React, { useState, useEffect, useRef } from 'react'
import { stage3Overview, stage3Groups, stage3Run, stage3Status } from '../api'

const TOOL_NAME = { chatgpt: 'ChatGPT', claude: 'Claude', gemini: 'Gemini', ALL: 'All tools' }
const n = (x) => (x ?? 0).toLocaleString()
const VERDICT = {
  all_needed:         { label: 'All needed',       cls: 'badge-green', help: 'Every member kills a mutant no other member kills. Nothing pruned.' },
  partially_prunable: { label: 'Partly prunable',  cls: 'badge-blue',  help: 'Some members only kill mutants that kept members also kill.' },
  collapse_to_one:    { label: 'Collapse to one',  cls: 'badge-red',   help: 'One member kills every mutant the group kills.' },
  inconclusive:       { label: 'Inconclusive',     cls: 'badge-blue',  help: 'No evidence to prune: no kills, too few passing tests, or no mutants. Everything kept.' },
}
const verdictOf = (v) => VERDICT[v] || (v?.startsWith('inconclusive') ? VERDICT.inconclusive : { label: v, cls: 'badge-blue' })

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
      <h3 className="text-sm font-semibold text-white mb-1">Per tool</h3>
      <p className="text-xs text-slate-400 mb-3">
        A near-duplicate is pruned only when every mutant it kills is also killed by a member of its group that is kept,
        so the mutation score cannot drop.
      </p>
      <table className="w-full text-sm">
        <thead>
          <tr className="text-xs text-slate-500 text-left border-b border-border">
            <th className="py-2 pr-3 font-medium">Tool</th>
            <th className="py-2 px-3 font-medium text-right">Tests</th>
            <th className="py-2 px-3 font-medium text-right">L3 groups</th>
            <th className="py-2 px-3 font-medium text-right">All needed</th>
            <th className="py-2 px-3 font-medium text-right">Partly prunable</th>
            <th className="py-2 px-3 font-medium text-right">Collapse to one</th>
            <th className="py-2 px-3 font-medium text-right">Inconclusive</th>
            <th className="py-2 px-3 font-medium text-right">Removed S2 + S3</th>
            <th className="py-2 px-3 font-medium text-right">Total reduction</th>
            <th className="py-2 pl-3 font-medium text-right">Mutation score before → after</th>
          </tr>
        </thead>
        <tbody>
          {rows.map(r => (
            <tr key={r.tool} className={`border-b border-border/60 ${r.tool === 'ALL' ? 'font-semibold text-white' : 'text-slate-300'}`}>
              <td className="py-2 pr-3">{TOOL_NAME[r.tool] || r.tool}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.tests)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.l3_groups)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.all_needed)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.partially_prunable)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.collapse_to_one)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.inconclusive)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{n(r.removed_stage2)} + {n(r.removed_stage3)}</td>
              <td className="py-2 px-3 text-right tabular-nums">{r.reduction_total_pct}%</td>
              <td className="py-2 pl-3 text-right tabular-nums">{r.score_original_pct}% → {r.score_after_pct}%</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function Group({ g }) {
  const v = verdictOf(g.verdict)
  return (
    <div className="card !p-4 space-y-2">
      <div className="flex flex-wrap items-center gap-2 text-xs">
        <span className="badge-blue">{TOOL_NAME[g.tool]}</span>
        <span className={v.cls} title={v.help}>{v.label}</span>
        <span className="font-mono text-slate-400 break-all">{g.module}</span>
        <span className="ml-auto text-slate-500">
          {g.group_id} · {g.mutants_valid} mutants · group kills {g.group_kills} · {g.pruned} pruned
        </span>
      </div>
      <div className="grid md:grid-cols-2 gap-2">
        {g.members.map(m => {
          const pruned = m.decision === 'prune'
          return (
            <div key={m.id} className={`min-w-0 rounded-lg border p-2 ${pruned ? 'border-red-800/60 bg-red-900/10' : 'border-border bg-surface'}`}>
              <div className="flex items-center gap-2 mb-1">
                <span className={pruned ? 'badge-red' : 'badge-green'}>{pruned ? 'prune' : 'keep'}</span>
                <span className="font-mono text-xs text-slate-300 truncate">
                  {m.func}{m.case !== null ? ` [case ${m.case}]` : ''}
                </span>
                <span className="ml-auto text-[11px] text-slate-500">kills {m.kills.length}</span>
              </div>
              <div className="text-[11px] text-slate-400 mb-1 break-all">{m.reason}</div>
              {m.kills.length > 0 && (
                <div className="text-[11px] font-mono text-slate-500 mb-1 break-all">{m.kills.join(' ')}</div>
              )}
              <pre className="text-xs font-mono text-slate-300 whitespace-pre-wrap max-h-56 overflow-auto">{m.code}</pre>
            </div>
          )
        })}
      </div>
    </div>
  )
}

function GroupBrowser({ projects }) {
  const [verdict, setVerdict] = useState('collapse_to_one')
  const [tool, setTool]       = useState('')
  const [project, setProject] = useState('')
  const [offset, setOffset]   = useState(0)
  const [data, setData]       = useState(null)
  const [err, setErr]         = useState('')
  const limit = 10

  useEffect(() => { setOffset(0) }, [verdict, tool, project])
  useEffect(() => {
    setData(null); setErr('')
    stage3Groups({ verdict: verdict || undefined, tool: tool || undefined, project: project || undefined, offset, limit })
      .then(r => setData(r.data)).catch(e => setErr(e.response?.data?.detail || e.message))
  }, [verdict, tool, project, offset])

  return (
    <div className="space-y-3">
      <div className="card space-y-3">
        <div>
          <h3 className="text-sm font-semibold text-white">Browse L3 groups</h3>
          <p className="text-xs text-slate-400 mt-0.5">
            {verdict ? verdictOf(verdict).help : 'All structure-only groups Stage 2 handed over.'} Mutant ids refer to
            stage3/mutation_cache/.
          </p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-2">
          <select className="select" value={verdict} onChange={e => setVerdict(e.target.value)}>
            <option value="">All verdicts</option>
            {Object.entries(VERDICT).map(([k, v]) => <option key={k} value={k}>{v.label}</option>)}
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
          {data.groups.map(g => <Group key={g.group_id} g={g} />)}
        </>
      )}
    </div>
  )
}

export default function Stage3() {
  const [data, setData]     = useState(null)
  const [err, setErr]       = useState('')
  const [status, setStatus] = useState(null)
  const timer = useRef(null)

  const load = () => { setErr(''); stage3Overview().then(r => setData(r.data)).catch(e => setErr(e.response?.data?.detail || e.message)) }

  const poll = () => {
    stage3Status().then(r => {
      setStatus(r.data)
      if (r.data.running) timer.current = setTimeout(poll, 3000)
      else if (r.data.finished) {
        if (r.data.returncode !== 0) setErr(`mutation_prune.py failed:\n${r.data.log.slice(-10).join('\n')}`)
        load()
      }
    }).catch(e => setErr(e.message))
  }

  useEffect(() => {
    load()
    stage3Status().then(r => { setStatus(r.data); if (r.data.running) poll() }).catch(() => {})
    return () => clearTimeout(timer.current)
  }, [])

  const run = async () => {
    setErr('')
    try { await stage3Run(); poll() }
    catch (e) { setErr(e.response?.data?.detail || e.message) }
  }

  const running = status?.running
  const header = (
    <div className="flex flex-wrap items-end justify-between gap-3">
      <div>
        <h2 className="text-lg font-semibold text-white">Stage 3 · Mutation Validation of Near-Duplicates</h2>
        <p className="text-xs text-slate-400 mt-0.5">
          Each structure-only (L3) group from Stage 2 is checked against first-order mutants of the function under test.
          Members whose killed mutants are all killed by other members are pruned.
          {data && <> Last run {data.generated_at} {data.from_cache
            ? '(report built from stage3/mutation_cache/).'
            : `(${Math.round(data.runtime_seconds / 60)} min).`}</>}
        </p>
      </div>
      <button onClick={run} disabled={running} className="btn-primary text-xs">
        {running ? 'Running Stage 3…' : 'Run Stage 3'}
      </button>
    </div>
  )
  const progress = running && status.log.length > 0 && (
    <div className="card text-xs font-mono text-slate-400 whitespace-pre-wrap">{status.log.slice(-3).join('\n')}</div>
  )

  if (err && !data) return <div className="space-y-4">{header}{progress}<div className="card text-red-300 text-sm whitespace-pre-wrap">{err}</div></div>
  if (!data) return <div className="space-y-4">{header}{progress}<div className="text-slate-400 text-sm">Loading Stage 3…</div></div>

  const t = data.totals
  const projects = [...new Set(data.per_project.map(r => r.project))].sort()
  const vf = data.verification
  const ops = Object.entries(data.mutants_by_operator).sort((a, b) => b[1] - a[1])

  return (
    <div className="space-y-4">
      {header}
      {progress}
      {err && <div className="card text-red-300 text-sm whitespace-pre-wrap">{err}</div>}

      <div className="grid grid-cols-2 md:grid-cols-5 gap-3">
        <Tile label="Modules analyzed" value={n(t.modules)} sub="test modules with a kill matrix" />
        <Tile label="Total mutants" value={n(t.mutants_valid)} sub="first-order AST mutants" />
        <Tile label="Killed" value={n(t.mutants_killed)} sub="detected by at least one passing test" />
        <Tile label="Survived" value={n(t.mutants_survived)} sub="no passing test fails" />
        <Tile label="Mutation score" value={`${t.score_original_pct}%`} sub="killed / total mutants (original suite)" />
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        <Tile label="L3 groups checked" value={n(t.l3_groups)} sub={`${n(t.group_tests_judged)} tests judged · ${n(t.mutants_valid)} mutants`} />
        <Tile label="Safely pruned (Stage 3)" value={n(t.removed_stage3)} sub={`on top of ${n(t.removed_stage2)} L2 duplicates from Stage 2`} />
        <Tile label="Total reduction" value={`${t.reduction_total_pct}%`} sub={`${n(t.kept)} of ${n(t.tests)} tests kept · stage3/pruned_tests/`} />
        <Tile label="Mutation score after pruning" value={`${t.score_original_pct}% → ${t.score_after_pct}%`}
          sub={vf.ran ? `re-run check: ${n(vf.matching)} / ${n(vf.modules)} pruned modules match` : 're-run check not run'} />
      </div>

      <ToolTable rows={[...data.per_tool, t]} />

      <div className="grid md:grid-cols-2 gap-4">
        <div className="card">
          <h3 className="text-sm font-semibold text-white mb-2">Verdicts</h3>
          <ul className="text-sm text-slate-300 space-y-1">
            {Object.entries(data.verdicts).sort((a, b) => b[1] - a[1]).map(([k, v]) => (
              <li key={k} className="flex justify-between"><span>{k.replaceAll('_', ' ')}</span><span className="tabular-nums">{n(v)}</span></li>
            ))}
          </ul>
        </div>
        <div className="card">
          <h3 className="text-sm font-semibold text-white mb-2">Mutants by operator</h3>
          <ul className="text-sm text-slate-300 space-y-1">
            {ops.map(([k, v]) => (
              <li key={k} className="flex justify-between gap-3">
                <span title={data.settings.operators[k]}><b>{k}</b> <span className="text-xs text-slate-500">{data.settings.operators[k]}</span></span>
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
