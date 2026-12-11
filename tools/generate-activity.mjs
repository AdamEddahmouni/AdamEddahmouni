/**
 * Contribution field.
 *
 * A restrained custom calendar drawn from the contribution counts captured by
 * tools/fetch-repo-data.mjs (tools/repo-data.json), not a third-party stats
 * card. Colour carries intensity on a teal ramp; the total is labelled with
 * its capture date so it is never mistaken for a live figure.
 *
 * The window opens on the first month with any public commit and ends on the
 * data's own capture date rather than a hardcoded day, so the plate cannot
 * silently describe a stale period or spend most of its width on empty weeks.
 * Because the cells scale with the number of weeks shown, month ticks are now
 * large enough to read and label the period on the grid itself.
 *
 * Cells are emitted as <use> references to one rounded rect per layout. The
 * earlier per-cell <rect> markup was the main reason this asset needed 51-59 KB.
 */

import { readFileSync } from 'node:fs'
import { join } from 'node:path'
import {
  ROOT, schemeOf, text, label, rule, grain, plateRect, plateClip,
} from './lib/svg.mjs'
import { asset } from './lib/asset.mjs'

const raw = JSON.parse(readFileSync(join(ROOT, 'tools', 'repo-data.json'), 'utf8'))
const byDay = raw.activity?.byDay ?? {}
const captured = raw.generated
if (!captured) throw new Error('repo-data.json has no capture date; run tools/fetch-repo-data.mjs')

const END = new Date(`${captured}T00:00:00Z`)
if (Number.isNaN(END.valueOf())) throw new Error(`repo-data capture date is invalid: ${captured}`)
// The window opens on the first month with any public commit, so the plate
// shows the active period at a readable size instead of a year that is mostly
// empty squares. It runs through the capture date inclusive; the final week is
// padded with blank cells rather than cut, so the latest commits are counted.
const activeKeys = Object.keys(byDay).filter((k) => byDay[k] > 0).sort()
if (!activeKeys.length) throw new Error('repo-data.json has no commit activity to draw')
const first = new Date(`${activeKeys[0].slice(0, 7)}-01T00:00:00Z`)
const start = new Date(first)
// Align to Sunday so the grid reads like a calendar.
while (start.getUTCDay() !== 0) start.setUTCDate(start.getUTCDate() - 1)
const DAY = 86_400_000
const WEEKS = Math.ceil(((END - start) / DAY + 1) / 7)

const days = []
for (let i = 0; i < WEEKS * 7; i++) {
  const d = new Date(start)
  d.setUTCDate(d.getUTCDate() + i)
  const key = d.toISOString().slice(0, 10)
  const count = d > END || d < first ? null : (byDay[key] ?? 0)
  days.push({ date: d, key, count })
}

const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
const MONTH_NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
  'August', 'September', 'October', 'November', 'December']
const sameYear = first.getUTCFullYear() === END.getUTCFullYear()
const RANGE = sameYear
  ? `${MONTHS[first.getUTCMonth()]} – ${MONTHS[END.getUTCMonth()]} ${END.getUTCFullYear()}`
  : `${MONTHS[first.getUTCMonth()]} ${first.getUTCFullYear()} – ${MONTHS[END.getUTCMonth()]} ${END.getUTCFullYear()}`
const PERIOD = `${MONTH_NAMES[first.getUTCMonth()]}${sameYear ? '' : ` ${first.getUTCFullYear()}`} to ` +
  `${MONTH_NAMES[END.getUTCMonth()]} ${END.getUTCFullYear()}`

// Week column where each month starts, for the month ticks.
const monthTicks = []
for (let i = 0; i < days.length; i++) {
  const d = days[i].date
  if (d.getUTCDate() === 1 && d >= first && d <= END) monthTicks.push({ week: Math.floor(i / 7), name: MONTHS[d.getUTCMonth()] })
}

const counted = days.filter((d) => d.count !== null)
const total = counted.reduce((sum, d) => sum + d.count, 0)
const max = Math.max(1, ...counted.map((d) => d.count))

// Supporting figures for the desktop plate, all derived from the same byDay
// counts as the total so the stat lines can never drift from the grid.
const activeDays = counted.filter((d) => d.count > 0)
const busiest = activeDays.reduce((top, d) => (d.count > top.count ? d : top), activeDays[0])
let streak = 0
let run = 0
for (const d of counted) {
  run = d.count > 0 ? run + 1 : 0
  streak = Math.max(streak, run)
}
const STATS = [
  ['ACTIVE DAYS', String(activeDays.length)],
  ['LONGEST STREAK', `${streak} DAYS`],
  ['BUSIEST DAY', `${MONTHS[busiest.date.getUTCMonth()]} ${busiest.date.getUTCDate()} · ${busiest.count} COMMITS`],
]

const level = (count) => {
  if (count === null) return -1
  if (count === 0) return 0
  const ratio = count / max
  if (ratio < 0.08) return 1
  if (ratio < 0.2) return 2
  if (ratio < 0.45) return 3
  return 4
}

const RAMPS = {
  dark: ['#16222B', '#0E3B3A', '#0F6E68', '#19A79E', '#22D3C5'],
  light: ['#EDE7DA', '#CDE7E3', '#8ACFC8', '#2E9A92', '#0B6E6A'],
}

async function render(scheme, layout) {
  const sc = schemeOf(scheme)
  const mobile = layout === 'mobile'
  const w = mobile ? 480 : 1200
  const pad = mobile ? 24 : 44

  // Cell size follows the number of weeks shown, so a short active period
  // fills the plate instead of sitting in one corner of it.
  const gridSpace = mobile ? w - pad * 2 : 760
  const unit = Math.min(mobile ? 20 : 30, Math.floor(gridSpace / WEEKS))
  const gap = Math.max(3, Math.round(unit * 0.18))
  const cell = unit - gap
  const gridW = WEEKS * unit - gap
  const gridH = 7 * unit - gap

  const gridX = mobile ? pad : w - pad - gridW
  const gridY = mobile ? 222 : 96
  const legendY = gridY + gridH + (mobile ? 36 : 34)
  const h = legendY + (mobile ? 30 : 28)

  const a = asset({
    w, h, scheme,
    path: `assets/activity/activity-${layout}-${scheme}.svg`,
    title: `Public commit activity, ${total} commits from ${PERIOD}`,
    desc:
      `A ${WEEKS}-week calendar of ${total} public commits from ${PERIOD}, captured from the GitHub API on ${captured}. ` +
      'Each square is one day; teal intensity indicates more commits. Public repositories only.',
    defs:
      plateClip('actPlate', w, h) +
      `<rect id="acell" width="${cell}" height="${cell}" rx="${(cell * 0.18).toFixed(1)}"/>`,
  })

  a.node(plateRect(w, h, sc.surface, sc.border))
  a.node(`<g clip-path="url(#actPlate)">`)

  a.node(label(pad, mobile ? 34 : 36, mobile ? 'GITHUB ACTIVITY' : `GITHUB ACTIVITY / ${RANGE}`, {
    size: mobile ? 16 : 12, tracking: mobile ? 1.4 : 1.9, fill: sc.textFaint,
  }))
  a.node(label(w - pad, mobile ? 34 : 36, `CAPTURED ${captured.toUpperCase()}`, {
    size: mobile ? 13 : 10.5, tracking: 1.2, fill: sc.textFaint, anchor: 'end',
  }))
  a.node(rule(pad, mobile ? 50 : 52, w - pad, mobile ? 50 : 52, sc.border, 0.85))

  // Month ticks: at this cell size they are legible, so they now carry the
  // period directly on the grid.
  for (const t of monthTicks) {
    a.node(label(gridX + t.week * unit, gridY - (mobile ? 10 : 12), t.name, {
      size: mobile ? 12 : 11, tracking: 1, fill: sc.textFaint,
    }))
  }

  // Cells grouped by intensity: five <g> elements instead of one <rect> per day.
  for (let lv = 0; lv <= 4; lv++) {
    const uses = []
    days.forEach((d, i) => {
      if (d.count === null) return
      if (level(d.count) !== lv) return
      const week = Math.floor(i / 7)
      const weekday = i % 7
      uses.push(
        `<use href="#acell" x="${(gridX + week * unit).toFixed(1)}" y="${(gridY + weekday * unit).toFixed(1)}"/>`,
      )
    })
    if (!uses.length) continue
    const ramp = RAMPS[scheme]
    a.node(`<g fill="${ramp[lv]}"${lv === 0 ? ' opacity=".75"' : ''}>${uses.join('')}</g>`)
  }

  // headline figure
  a.node(text(pad, mobile ? 122 : 142, String(total), {
    family: 'serif', size: mobile ? 54 : 62, weight: 500, fill: sc.text, tracking: -1,
  }))
  a.node(label(pad, mobile ? 148 : 166, 'PUBLIC COMMITS', {
    size: mobile ? 17 : 13, tracking: mobile ? 1.2 : 1.8, fill: sc.textMuted,
  }))
  a.node(label(pad, mobile ? 168 : 184, mobile ? RANGE : 'FOUR FEATURED REPOSITORIES', {
    size: mobile ? 12 : 10.5, tracking: mobile ? 0.8 : 1.1, fill: sc.textFaint,
  }))

  // stat lines, desktop only: fills the column under the headline figure and
  // ends on the grid's last row so both columns share a bottom edge.
  if (!mobile) {
    const colEnd = gridX - 48
    const rowGap = 26
    const lastRow = gridY + gridH - 4
    const firstRow = lastRow - rowGap * (STATS.length - 1)
    a.node(rule(pad, firstRow - 26, colEnd, firstRow - 26, sc.border, 0.85))
    STATS.forEach(([name, value], i) => {
      const y = firstRow + i * rowGap
      a.node(label(pad, y, name, { size: 10.5, tracking: 1.1, fill: sc.textFaint }))
      a.node(label(colEnd, y, value, { size: 12, tracking: 1, fill: sc.textMuted, anchor: 'end' }))
    })
  }

  // legend
  const step = mobile ? 17 : 18
  const legendX = w - pad - step * 5 - (mobile ? 46 : 38)
  a.node(label(legendX - 12, legendY + 6, 'LESS', {
    size: mobile ? 13 : 11, tracking: 1, fill: sc.textFaint, anchor: 'end',
  }))
  for (let i = 0; i < 5; i++) {
    a.node(`<rect x="${legendX + i * step}" y="${legendY - (mobile ? 4 : 3)}" width="${mobile ? 12 : 11}" height="${mobile ? 12 : 11}" rx="2" fill="${RAMPS[scheme][i]}"/>`)
  }
  a.node(label(legendX + 5 * step + 8, legendY + 6, 'MORE', {
    size: mobile ? 13 : 11, tracking: 1, fill: sc.textFaint,
  }))

  a.node(grain(sc, w, h))
  a.node(`</g>`)
  await a.commit()
}

for (const layout of ['desktop', 'mobile']) {
  for (const scheme of ['dark', 'light']) await render(scheme, layout)
}
console.log(`activity done — ${total} contributions, ${WEEKS} weeks, ${RANGE}, through ${captured}`)
