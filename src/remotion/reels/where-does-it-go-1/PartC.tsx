/* Part C · why you keep a name (beats 10-14), and Amazon's padlocks (beat 15).
   People type the name: little search boxes all around type relentless.com and run down the thread to Amazon.
   "Whoever holds it decides." Then Amazon's own typos: amazon.com loses a letter (amzon.com), two letters swap
   (amaozn.com), and all eleven verified typos thread home in teal. "Drop the O from dot com": a big amazon.com drops its
   orange o and becomes amazon.cm, and the camera flies down to Cameroon on the map: 2018's thousand .cm lookalikes and
   the fake virus alerts; 2024's three most-copied brands; then amazon.cm threads all the way home while the camera
   follows. On "guards", every typo gets a padlock. Facts: fact-check-claude.md (Dec 9-10). */
import type { CSSProperties } from 'react';
import { Img, staticFile } from 'remotion';
import map from '../../../../youtube/02_videos/2026-W50_amazon-typo-domains/style-canvas/cameroon-map.json';
import { prog, useTime } from '../../lib/anim';
import { curve, DomainPill, kicker, Padlock, pillW, pop, Pulses, rise, Thread, typed } from './bits';
import { aThread } from './PartB';
import { at, voEnd, word, wordEnd } from './timeline';
import { A_END, bez, browserEdge, C, CHECKED, ease, inOut, lerp, smooth, type P } from './world';

const T = {
    people: word(10, 'people'),
    whoever: word(10, 'whoever'),
    type: word(11, 'type'),
    missing: word(11, 'missing'),
    swapped: word(11, 'swapped'),
    every: word(11, 'every'),
    lands: word(11, 'lands'),
    owns: word(11, 'owns'),
    c12: at(12),
    drop: word(12, 'drop'),
    cm: word(12, 'cm'),
    internet: word(12, 'internet'),
    cameroon: word(12, 'cameroon'),
    y2018: word(13, '2018'),
    thousand: word(13, 'thousand'),
    walmart: word(13, 'walmart'),
    chase: word(13, 'chase'),
    costco: word(13, 'costco'),
    fake: word(13, 'fake'),
    c14: at(14),
    amazon14: word(14, 'amazon'),
    holds: word(14, 'holds'),
    even: word(14, 'even'),
    home14: wordEnd(14, 'home'),
    guards: word(15, 'guards'),
    gone: voEnd(17),
    mapOff: word(14, 'even') - 0.5, // the camera leaves Cameroon
};

// ---------------------------------------------------------------- beat 10: people type it
const BUBBLES: P[] = [[560, 230], [980, 140], [600, 860], [1040, 960], [470, 520], [1010, 760], [700, 380], [820, 1060]];
function Bubbles({ t }: { t: number }) {
    const th = aThread();
    return (
        <>
            {BUBBLES.map(([x, y], i) => {
                const s0 = T.people - 0.2 + i * 0.62;
                if (t < s0 || t > s0 + 2.6) return null;
                const text = typed(t, 'relentless.com', s0 + 0.15, s0 + 0.6, i + 1);
                const fly = ease(t, s0 + 0.85, 0.5, inOut);
                const box = rise(t, s0, 0.3, 10);
                const gone = 1 - smooth(prog(t, s0 + 0.8, s0 + 1.0));
                const [dx, dy] = [lerp(x + 180, A_END.pill.left - 6, fly), lerp(y, A_END.pill.y, fly) - Math.sin(Math.PI * fly) * 60];
                return (
                    <div key={i}>
                        {gone > 0 && (
                            <div style={{ position: 'absolute', left: x, top: y - 30, width: 360, height: 60, borderRadius: 30, background: '#FFFFFF', boxShadow: '0 14px 30px rgba(0,0,0,0.35)',
                                display: 'flex', alignItems: 'center', paddingLeft: 26, boxSizing: 'border-box', fontSize: 26, fontWeight: 500, color: C.ink, ...box, opacity: Number(box.opacity) * gone }}>
                                {text}<span style={{ width: 3, height: 28, marginLeft: 2, background: C.blue }} />
                            </div>
                        )}
                        {fly > 0 && fly < 1 && <div style={{ position: 'absolute', left: dx - 9, top: dy - 9, width: 18, height: 18, borderRadius: 9, background: '#FFFFFF', boxShadow: '0 0 14px rgba(124,183,232,0.9)' }} />}
                        <Pulses pts={th} t={t} from={s0 + 1.35} to={s0 + 1.36} every={1} dur={0.85} />
                    </div>
                );
            })}
        </>
    );
}

// ---------------------------------------------------------------- beat 11: Amazon's typos come home
/** The eleven typos (all held by Amazon Technologies, all land on www.amazon.com; checked Dec 10). */
const TYPOS: { d: string; x: number; y: number; side: 'r' | 't' | 'b' }[] = [
    { d: 'amzon.com', x: 3120, y: 250, side: 'r' }, { d: 'amaozn.com', x: 3120, y: 430, side: 'r' },
    { d: 'amazn.com', x: 3120, y: 610, side: 'r' }, { d: 'amazom.com', x: 3120, y: 790, side: 'r' }, { d: 'amazoon.com', x: 3120, y: 970, side: 'r' },
    { d: 'amzaon.com', x: 3120, y: 1150, side: 'r' }, { d: 'amazonn.com', x: 1680, y: 150, side: 't' }, { d: 'amaon.com', x: 2330, y: 120, side: 't' },
    { d: 'anazon.com', x: 1640, y: 930, side: 'b' }, { d: 'amazno.com', x: 2050, y: 1040, side: 'b' }, { d: 'amozon.com', x: 2400, y: 930, side: 'b' },
];
const typoThread = (i: number): [P, P, P, P] => {
    const { d, x, y, side } = TYPOS[i];
    const be = browserEdge(), w = pillW(d, 30);
    if (side === 'r') {
        const b: P = [be.right + 6, lerp(be.top + 60, be.bottom - 60, Math.min(1, Math.max(0, (y - 250) / 900)))];
        return curve([x - 4, y], b, 0);
    }
    const a: P = [x + w / 2, side === 't' ? y + 30 : y - 30];
    const b: P = [lerp(be.left + 60, be.right - 60, Math.min(1, Math.max(0, (a[0] - 1700) / 1100))), side === 't' ? be.top - 6 : be.bottom + 6];
    const my = (a[1] + b[1]) / 2;
    return [a, [a[0], my], [b[0], my], b];
};
/** amazon.com losing a letter, or swapping two: the moment a typo is made, then the pill it becomes. */
function TypoMoment({ t, x, y, a, kind }: { t: number; x: number; y: number; a: number; kind: 'missing' | 'swapped' }) {
    const k = ease(t, a, 0.55, inOut);
    const ch = 'amazon.com'.split('');
    const em = 30 * 0.6;
    return (
        <DomainPill x={x} y={y} text={<span style={{ display: 'inline-flex' }}>{ch.map((c, i) => {
            const s: CSSProperties = { display: 'inline-block', whiteSpace: 'pre' };
            if (kind === 'missing' && i === 2) return <span key={i} style={{ ...s, maxWidth: em * (1 - k), opacity: 1 - k, transform: `translateY(${-k * 30}px)`, color: C.orange }}>{c}</span>;
            if (kind === 'swapped' && (i === 3 || i === 4)) {
                const dir = i === 3 ? 1 : -1;
                return <span key={i} style={{ ...s, transform: `translate(${dir * k * em * 0.95}px, ${-Math.sin(Math.PI * k) * 22 * dir}px)`, color: k > 0 && k < 1.2 ? C.orange : undefined }}>{c}</span>;
            }
            return <span key={i} style={s}>{c}</span>;
        })}</span>} style={pop(t, a - 0.45, 0.35)} />
    );
}
function Typos({ t }: { t: number }) {
    const owns = rise(t, T.lands + 0.4, 0.4, 10, T.c12 - 0.2);
    return (
        <>
            {TYPOS.map((ty, i) => {
                const a = i === 0 ? T.missing - 0.1 : i === 1 ? T.swapped - 0.15 : T.every - 0.2 + (i - 2) * 0.07;
                const draw = ease(t, T.lands - 0.35 + i * 0.05, 0.6, inOut);
                const lock = pop(t, T.guards - 0.1 + i * 0.06, 0.35);
                const pw = pillW(ty.d, 30);
                return (
                    <div key={ty.d}>
                        <Thread pts={typoThread(i)} draw={draw} color={C.teal} width={5} end="home" />
                        {i < 2 && t < a + 0.6 ? <TypoMoment t={t} x={ty.x} y={ty.y} a={a} kind={i === 0 ? 'missing' : 'swapped'} />
                            : <DomainPill x={ty.x} y={ty.y} text={ty.d} style={i < 2 ? {} : pop(t, a, 0.35)} />}
                        {t > T.guards - 0.2 && <Padlock x={ty.x + pw + 22} y={ty.y} s={0.9} style={lock} />}
                    </div>
                );
            })}
            <div style={{ position: 'absolute', left: 1440, top: 676, fontSize: 28, fontWeight: 700, color: C.teal, whiteSpace: 'nowrap', ...owns }}>
                All 11 held by Amazon<div style={{ fontSize: 17, fontWeight: 500, color: C.soft, marginTop: 4 }}>registry checked {CHECKED}</div>
            </div>
        </>
    );
}

// ---------------------------------------------------------------- beat 12: drop the o
function DotCm({ t }: { t: number }) {
    const box = rise(t, T.c12 + 0.25, 0.5, 30, T.internet + 0.4, 0.5);
    const fall = prog(t, T.drop + 0.1, T.drop + 0.8);
    const close = ease(t, T.drop + 0.55, 0.45, inOut);
    const hl = ease(t, T.cm - 0.1, 0.4);
    if (Number(box.opacity) <= 0) return null;
    return (
        <div style={{ position: 'absolute', left: 3300, top: 420, width: 2000, textAlign: 'center', fontSize: 200, fontWeight: 600, letterSpacing: '-0.03em', whiteSpace: 'nowrap', ...box }}>
            amazon<span style={{ color: hl > 0 ? C.lblue : undefined }}>.c</span>
            <span style={{ display: 'inline-block', width: `${(1 - close) * 0.62}em`, overflow: 'visible', position: 'relative', verticalAlign: 'top' }}>
                <span style={{ position: 'absolute', left: 0, top: 0, color: C.orange, opacity: 1 - smooth(prog(t, T.drop + 0.5, T.drop + 0.8)),
                    transform: `translateY(${fall * fall * 420}px) rotate(${fall * 70}deg)` }}>o</span>
            </span>
            <span style={{ color: hl > 0 ? C.lblue : undefined }}>m</span>
        </div>
    );
}

// ---------------------------------------------------------------- beats 12-14: Cameroon
const MAP = { x: 3340, y: 1180 };
function CameroonMap({ t }: { t: number }) {
    const inK = ease(t, T.internet - 0.7, 0.8);
    if (inK <= 0 || t > T.mapOff + 0.6) return null;
    const border = ease(t, T.cameroon - 0.35, 1.1, inOut);
    const label = rise(t, T.cameroon - 0.1, 0.45, 14);
    const sh = '0 2px 10px rgba(11,18,32,0.9)';
    return (
        <div style={{ position: 'absolute', left: MAP.x, top: MAP.y, width: 1920, height: 1080, opacity: inK * (1 - ease(t, T.mapOff, 0.8)) * (1 - 0.6 * ease(t, T.c14 - 0.3, 0.6)) }}>
            <Img src={staticFile('audio/where-does-it-go-1/img/cameroon-relief.png')} style={{ position: 'absolute', left: 0, top: 0, width: 1920, height: 1080 }} />
            <svg style={{ position: 'absolute', left: 0, top: 0 }} width="1920" height="1080" aria-hidden="true" fill="none">
                <path d={map.others} stroke="rgba(255,255,255,0.16)" strokeWidth={1.5} />
                <path d={map.border} stroke="#FFFFFF" strokeWidth={3.5} strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - border} />
            </svg>
            {/* feathered edges: the map melts into the navy instead of ending in a rectangle */}
            <div style={{ position: 'absolute', inset: 0, boxShadow: `inset 0 0 140px 90px ${C.navy}` }} />
            {map.cities.map((c) => (
                <div key={c.name} style={{ opacity: ease(t, T.cameroon + 0.4, 0.4) }}>
                    <div style={{ position: 'absolute', left: c.x - (c.capital ? 12 : 9), top: c.y - (c.capital ? 12 : 9), width: c.capital ? 24 : 18, height: c.capital ? 24 : 18, borderRadius: '50%', background: '#FFFFFF', boxShadow: `0 0 0 4px ${C.navy}` }} />
                    <div style={{ position: 'absolute', top: c.y - 22, fontSize: 32, fontWeight: 700, textShadow: sh, ...(c.capital ? { left: c.x + 24 } : { left: c.x - 24, transform: 'translateX(-100%)' }) }}>{c.name}</div>
                </div>
            ))}
            <div style={{ position: 'absolute', left: 120, top: 100, display: 'flex', alignItems: 'baseline', gap: 26, textShadow: sh, ...label }}>
                <span style={{ fontSize: 92, fontWeight: 800, letterSpacing: '-0.04em' }}>Cameroon</span>
                <span style={{ fontSize: 44, fontWeight: 700, color: C.lblue }}>.cm</span>
            </div>
        </div>
    );
}
/** 2018: the lookalikes (KrebsOnSecurity, 2018-03-29); 2024: the three most-copied brands (Zscaler ThreatLabz, 2024-09-10). */
function Research({ t }: { t: number }) {
    const card = rise(t, T.y2018 - 0.2, 0.5, 24, T.mapOff, 0.8);
    if (Number(card.opacity) <= 0) return null;
    const n = Math.round(1000 * out2(prog(t, T.thousand - 0.15, T.thousand + 0.7)));
    const p2018 = 1 - smooth(prog(t, T.c14 - 0.3, T.c14 + 0.1));
    const p2024 = smooth(prog(t, T.c14 - 0.1, T.c14 + 0.3));
    const pills: [string, number][] = [['walmart.cm', T.walmart], ['chase.cm', T.chase], ['costco.cm', T.costco]];
    const bars: [string, number, string][] = [['Google', 28.8, C.blue], ['Microsoft', 23.6, C.blue], ['Amazon', 22.3, C.orange]];
    return (
        <div style={{ position: 'absolute', left: MAP.x + 1150, top: MAP.y + 190, width: 690, height: 720, borderRadius: 26, background: 'rgba(16,22,31,0.94)', border: '1px solid rgba(124,183,232,0.25)',
            boxShadow: '0 30px 70px rgba(0,0,0,0.45)', padding: '40px 44px', boxSizing: 'border-box', ...card }}>
            {p2018 > 0 && (
                <div style={{ position: 'absolute', left: 44, top: 40, right: 44, opacity: p2018 }}>
                    <div style={kicker}>2018 · A SECURITY RESEARCHER FOUND</div>
                    <div style={{ marginTop: 14, height: 140, fontSize: 120, fontWeight: 800, letterSpacing: '-0.04em', fontVariantNumeric: 'tabular-nums', opacity: ease(t, T.thousand - 0.2, 0.25) }}>{n.toLocaleString('en-US')}{n >= 1000 ? '+' : ''}</div>
                    <div style={{ fontSize: 30, fontWeight: 600, color: C.soft, marginTop: -6 }}>.cm lookalike domains</div>
                    {pills.map(([d, a], i) => {
                        const alert = pop(t, T.fake - 0.1 + i * 0.12, 0.35);
                        return (
                            <div key={d} style={{ position: 'absolute', left: 0, top: 260 + i * 108 }}>
                                <DomainPill x={0} y={0} text={d} size={26} style={pop(t, a - 0.15, 0.35)} />
                                <svg style={{ position: 'absolute', left: 230, top: -2, overflow: 'visible', opacity: Number(alert.opacity) }} width="1" height="1"><path d="M0 0 H60" stroke={C.red} strokeWidth={4} strokeLinecap="round" /></svg>
                                <div style={{ position: 'absolute', left: 300, top: -36, width: 300, padding: '10px 14px', borderRadius: 12, background: '#FFFFFF', color: C.ink, border: `3px solid ${C.red}`, boxSizing: 'border-box', ...alert, transformOrigin: '0 50%' }}>
                                    <div style={{ fontSize: 20, fontWeight: 800, color: C.red }}>⚠ Virus detected!</div>
                                    <div style={{ fontSize: 14, color: C.ink2, marginTop: 2 }}>Call support now</div>
                                </div>
                            </div>
                        );
                    })}
                    <div style={{ position: 'absolute', left: 300, top: 600, fontSize: 16, fontWeight: 700, letterSpacing: '0.12em', color: C.soft, opacity: ease(t, T.fake, 0.4) }}>FAKE ALERTS · ILLUSTRATION</div>
                    <div style={{ position: 'absolute', left: 0, top: 632, fontSize: 17, color: C.soft }}>Source: KrebsOnSecurity, Mar 29, 2018</div>
                </div>
            )}
            {p2024 > 0 && (
                <div style={{ position: 'absolute', left: 44, top: 40, right: 44, opacity: p2024 }}>
                    <div style={kicker}>2024 · THE MOST-COPIED BRANDS</div>
                    <div style={{ marginTop: 10, fontSize: 22, color: C.soft }}>share of typosquatting and brand-impersonation cases</div>
                    {bars.map(([b, v, col], i) => {
                        const g = ease(t, T.amazon14 - 0.9 + i * 0.35, 0.6);
                        return (
                            <div key={b} style={{ marginTop: i ? 30 : 46 }}>
                                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 30, fontWeight: 700 }}><span>{b}</span><span style={{ color: C.soft, opacity: g }}>{v.toFixed(1)}%</span></div>
                                <div style={{ marginTop: 10, height: 26, borderRadius: 13, background: 'rgba(185,198,216,0.12)' }}>
                                    <div style={{ width: `${(v / 30) * 100 * g}%`, height: 26, borderRadius: 13, background: col }} />
                                </div>
                            </div>
                        );
                    })}
                    <div style={{ marginTop: 40, fontSize: 17, color: C.soft }}>Source: Zscaler ThreatLabz, Sept 2024</div>
                </div>
            )}
        </div>
    );
}
const out2 = (x: number) => 1 - (1 - x) * (1 - x);

/** "Even amazon dot C-M takes you home": from the map, a teal thread all the way back to Amazon's door. */
function CmHome({ t }: { t: number }) {
    const pill = pop(t, T.holds - 0.1, 0.4);
    if (Number(pill.opacity) <= 0) return null;
    const x = MAP.x + 130, y = MAP.y + 290;
    const be = browserEdge();
    // up from the map, then through the gap between the bottom typos and the right-hand column, into the door from below
    const ex = be.right - 46;
    const pts: [P, P, P, P] = [[x + pillW('amazon.cm', 30) / 2, y - 32], [x + 120, 900], [ex, be.bottom + 520], [ex, be.bottom + 6]];
    const draw = ease(t, T.even - 0.2, 1.7, inOut);
    const ride = 0.82 * ease(t, T.even - 0.1, 1.7, inOut);
    const [rx, ry] = bez(...pts, ride);
    const w = pillW('amazon.cm', 30);
    return (
        <>
            <Thread pts={pts} draw={draw} color={C.teal} width={6} end="home" />
            <DomainPill x={lerp(x, rx - w / 2, Math.min(1, ride * 4))} y={lerp(y, ry + 32, Math.min(1, ride * 4))} text="amazon.cm" style={pill} />
            <Pulses pts={pts} t={t} from={T.home14 - 0.2} to={T.home14} every={1} dur={1.1} />
        </>
    );
}

export function PartC() {
    const t = useTime();
    if (t < at(10) - 1 || t > T.gone + 1) return null;
    const cap = rise(t, T.whoever - 0.1, 0.45, 16, at(11) - 0.45, 0.3);
    const fadeAll = 1 - ease(t, word(17, 'other') - 0.45, 0.7); // the typos make way for the three rows
    return (
        <div style={{ position: 'absolute', left: 0, top: 0, opacity: fadeAll }}>
            <Bubbles t={t} />
            <div style={{ position: 'absolute', left: 1500, top: 60, transform: 'translateX(-50%)', fontSize: 60, fontWeight: 800, letterSpacing: '-0.03em', whiteSpace: 'nowrap', ...cap,
                ...(cap.transform ? { transform: `translateX(-50%) ${cap.transform}` } : {}) }}>
                Whoever holds it <span style={{ color: C.lblue }}>decides where they go.</span>
            </div>
            <div style={{ position: 'absolute', left: 0, top: 0, opacity: (1 - ease(t, T.c12 - 0.2, 0.6)) + ease(t, T.even - 0.7, 0.6) }}><Typos t={t} /></div>
            <DotCm t={t} />
            <CameroonMap t={t} />
            <Research t={t} />
            <CmHome t={t} />
        </div>
    );
}
