/* Part B · the root: the name it almost had (beats 5-9). The camera follows the thread down from "1994".
   A company-name form; "Cadabra" types in (abra-cadabra sparkles); a phone line carries the name and it arrives as
   "Cadaver?"; the name is struck in red (a dead end). A list of new names; "Relentless" is written in; relentless.com
   pops out, registered Sep 25, 1994, and rides with the camera back up to its place on the thread to Amazon. Then the
   turn: how it got the name, not why it never let it go. */
import { prog, useTime } from '../../lib/anim';
import { DomainPill, kicker, Pulses, pop, rise, Thread, typed } from './bits';
import { voEnd, word, wordEnd } from './timeline';
import { A_END, browserEdge, C, ease, inOut, jit, lerp, smooth, type P } from './world';

const T = {
    start: word(5, '1994') - 0.6,
    year: word(5, '1994'),
    cadabra: word(5, 'cadabra'),
    abra: word(5, 'abracadabra'),
    lawyer: word(6, 'lawyer'),
    phone: word(6, 'phone'),
    cadaver: word(6, 'cadaver'),
    cadaverEnd: wordEnd(6, 'cadaver'),
    list: word(7, 'list'),
    relentless: word(7, 'relentless'),
    registered: word(7, 'registered'),
    dot: word(7, 'dot'),
    picked: word(8, 'picked'),
    amazon: word(8, 'amazon'),
    never: word(8, 'never'),
    how: word(9, 'how'),
    why: word(9, 'why'),
    end: voEnd(9),
};
/** The thread from part A, relentless.com → Amazon's door (the same curve part A drew). */
export const aThread = (): [P, P, P, P] => {
    const a: P = [A_END.pill.right, A_END.pill.y];
    const b: P = [browserEdge().left - 6, A_END.browser.cy];
    return [a, [a[0] + (b[0] - a[0]) * 0.35, a[1] - 70], [a[0] + (b[0] - a[0]) * 0.62, b[1] + 80], b];
};

const CARD = { x: 190, y: 1250, w: 780, h: 290 };
const LIST = { x: 1140, y: 1170, w: 600, h: 520 };
const PILL_B: P = [1170, 1850];

export function PartB() {
    const t = useTime();
    if (t < T.start - 0.5 || t > voEnd(9) + 2) return null;
    const down: [P, P, P, P] = [A_END.node1994, [330, 980], [120, 1200], [CARD.x, CARD.y + CARD.h / 2]];
    const downDraw = ease(t, T.start - 0.3, 1.4, inOut);
    // the field
    const card = rise(t, T.year - 0.35, 0.5, 24);
    const name = typed(t, 'Cadabra', T.cadabra - 0.05, T.cadabra + 0.45, 7);
    const abraW = smooth(prog(t, T.abra - 0.1, T.abra + 0.25)) * (1 - smooth(prog(t, T.abra + 1.1, T.abra + 1.45)));
    const caret = t < T.cadabra + 0.5 && Math.cos(t * Math.PI * 2.2) > -0.2;
    const strike = ease(t, T.cadaverEnd + 0.15, 0.4);
    // the phone line
    const line = ease(t, T.lawyer - 0.25, 0.4) * (1 - ease(t, T.list - 0.2, 0.35));
    const wave = ease(t, T.phone - 0.4, 0.6);
    const bubble = ease(t, T.phone - 0.05, 0.35);
    const morph = smooth(prog(t, T.cadaver - 0.1, T.cadaver + 0.35));
    // the list
    const list = rise(t, T.list - 0.25, 0.5, 24);
    const write = smooth(prog(t, T.relentless - 0.05, T.relentless + 0.55));
    const ring = ease(t, T.relentless + 0.6, 0.5);
    // relentless.com pops out, then rides back up with the camera to its place on the thread
    const popK = ease(t, T.registered - 0.05, 0.5);
    const ride = ease(t, T.picked - 0.35, 1.1, inOut);
    const from: P = [lerp(LIST.x + 40, PILL_B[0], popK), lerp(LIST.y + 268, PILL_B[1], popK)];
    const to: P = [A_END.pill.left, A_END.pill.y];
    const pillXY: P = [lerp(from[0], to[0], ride), lerp(from[1], to[1], ride)];
    const pillO = popK > 0 ? Math.min(1, popK * 3) * (1 - smooth(prog(ride, 0.7, 0.97))) : 0;
    const reg = rise(t, T.registered + 0.15, 0.4, 12);
    const regO = Number(reg.opacity) * (1 - smooth(prog(ride, 0.5, 0.85)));
    // back home: Amazon's door, the thread pulsing, the name kept
    const th = aThread();
    const glow = smooth(prog(t, T.amazon - 0.2, T.amazon + 0.3)) * (1 - smooth(prog(t, voEnd(9) + 0.3, voEnd(9) + 0.9)));
    const be = browserEdge();
    const kept = rise(t, T.never - 0.1, 0.4, 10, voEnd(9) + 0.4);
    const q1 = rise(t, T.how - 0.1, 0.45, 20, voEnd(9) + 0.4);
    const q2 = rise(t, T.why - 0.1, 0.45, 20, voEnd(9) + 0.4);
    const dim = 1 - 0.55 * ease(t, T.why - 0.1, 0.4);
    return (
        <>
            {/* the thread, down from 1994 */}
            <Thread pts={down} draw={downDraw} />
            <div style={{ position: 'absolute', left: 900, top: 1050, fontSize: 330, fontWeight: 800, letterSpacing: '-0.05em', color: 'rgba(124,183,232,0.06)', opacity: downDraw }}>1994</div>

            {/* the company-name form */}
            <div style={{ position: 'absolute', left: CARD.x, top: CARD.y, width: CARD.w, height: CARD.h, borderRadius: 22, background: '#151C25', border: '1px solid rgba(124,183,232,0.22)',
                boxShadow: '0 30px 70px rgba(0,0,0,0.4)', padding: '34px 40px', boxSizing: 'border-box', ...card }}>
                <div style={kicker}>A NEW COMPANY · 1994</div>
                <div style={{ marginTop: 26, fontSize: 22, color: C.soft }}>Company name</div>
                <div style={{ marginTop: 12, height: 104, borderRadius: 14, background: '#FFFFFF', display: 'flex', alignItems: 'center', padding: '0 30px', fontSize: 64, fontWeight: 600, color: C.ink, position: 'relative', overflow: 'hidden' }}>
                    <span style={{ display: 'inline-block', maxWidth: 160 * abraW, overflow: 'hidden', color: C.blue, fontStyle: 'italic', whiteSpace: 'nowrap', opacity: abraW }}>abra</span>
                    <span style={{ position: 'relative' }}>
                        {name}
                        {strike > 0 && <span style={{ position: 'absolute', left: -6, top: '52%', height: 7, width: `calc(${strike * 100}% + 12px)`, background: C.red, borderRadius: 4 }} />}
                    </span>
                    {caret && <span style={{ width: 4, height: 64, marginLeft: 4, background: C.blue }} />}
                </div>
            </div>
            {/* abra-cadabra: a few sparks */}
            {[0, 1, 2, 3, 4].map((i) => {
                const a = T.abra + i * 0.07;
                const k = prog(t, a, a + 0.7);
                if (k <= 0 || k >= 1) return null;
                const x = CARD.x + 140 + i * 120 + jit(i, 2) * 30, y = CARD.y + 70 + jit(i, 4) * 30 - k * 60;
                return <div key={i} style={{ position: 'absolute', left: x, top: y, fontSize: 34, color: C.lblue, opacity: Math.sin(Math.PI * k), transform: `scale(${0.6 + k}) rotate(${k * 90}deg)` }}>✦</div>;
            })}

            {/* the phone line: the name goes in as Cadabra, comes out as cadaver */}
            {line > 0 && (
                <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity: line }} width="1" height="1" aria-hidden="true">
                    <path d={Array.from({ length: 61 }, (_, i) => {
                        const u = i / 60, x = CARD.x + CARD.w + 96 + u * 250 * wave;
                        const y = CARD.y + 190 + Math.sin(u * 22 - t * 14) * 16 * Math.sin(Math.PI * u) * (0.4 + 0.6 * smooth(prog(t, T.phone, T.cadaver)));
                        return `${i ? 'L' : 'M'}${x.toFixed(1)} ${y.toFixed(1)}`;
                    }).join(' ')} stroke={C.lblue} strokeWidth={4} fill="none" strokeLinecap="round" />
                </svg>
            )}
            {line > 0 && <Handset x={CARD.x + CARD.w + 30} y={CARD.y + 162} o={line} />}
            {bubble > 0 && line > 0 && (
                <div style={{ position: 'absolute', left: 1330, top: CARD.y + 110, padding: '22px 34px', borderRadius: 24, background: '#FFFFFF', color: C.ink, fontSize: 60, fontWeight: 700,
                    letterSpacing: '-0.02em', opacity: bubble * line, transform: `scale(${0.8 + 0.2 * bubble})`, transformOrigin: '0 50%', boxShadow: '0 24px 50px rgba(0,0,0,0.35)', whiteSpace: 'nowrap' }}>
                    “Cada<span style={{ display: 'inline-grid' }}>
                        <span style={{ gridArea: '1 / 1', opacity: 1 - morph, filter: `blur(${morph * 6}px)` }}>bra</span>
                        <span style={{ gridArea: '1 / 1', opacity: morph, filter: `blur(${(1 - morph) * 6}px)` }}>ver?</span>
                    </span>”
                    <div style={{ position: 'absolute', left: 34, bottom: -34, fontSize: 18, fontWeight: 600, color: C.soft, letterSpacing: '0.04em', opacity: morph }}>what the lawyer heard</div>
                </div>
            )}

            {/* the list of new names */}
            <div style={{ position: 'absolute', left: LIST.x, top: LIST.y, width: LIST.w, height: LIST.h, borderRadius: 22, background: '#151C25', border: '1px solid rgba(124,183,232,0.22)',
                boxShadow: '0 30px 70px rgba(0,0,0,0.4)', padding: '36px 44px', boxSizing: 'border-box', ...list }}>
                <div style={kicker}>NEW NAMES?</div>
                {[0.62, 0.48, -1, 0.7, 0.4].map((w, i) => (
                    <div key={i} style={{ marginTop: i ? 22 : 30, height: 62, display: 'flex', alignItems: 'center', borderBottom: '1px solid rgba(124,183,232,0.14)' }}>
                        {w > 0 ? <div style={{ width: `${w * 100}%`, height: 16, borderRadius: 8, background: 'rgba(185,198,216,0.16)' }} /> : (
                            <div style={{ position: 'relative', fontSize: 50, fontWeight: 700, letterSpacing: '-0.02em', color: '#FFFFFF', clipPath: `inset(0 ${(1 - write) * 100}% 0 0)` }}>
                                Relentless
                                <div style={{ position: 'absolute', left: -16, top: -10, right: -16, bottom: -10, borderRadius: 40, border: `4px solid ${C.blue}`, opacity: ring, transform: `scale(${0.9 + 0.1 * ring})` }} />
                            </div>
                        )}
                    </div>
                ))}
            </div>

            {/* relentless.com, registered; it goes back to its place */}
            {pillO > 0 && <DomainPill x={pillXY[0]} y={pillXY[1]} text="relentless.com" size={34} style={{ opacity: pillO, transform: `scale(${0.7 + 0.3 * Math.min(1, popK * 1.4)})` }} />}
            <div style={{ position: 'absolute', left: pillXY[0] + 6, top: pillXY[1] + 50, ...kicker, fontSize: 22, ...reg, opacity: regO }}>REGISTERED · SEP 25, 1994</div>

            {/* home: the door glows, the thread pulses, the name is kept */}
            {glow > 0 && <div style={{ position: 'absolute', left: be.left - 8, top: be.top - 8, width: be.right - be.left + 16, height: be.bottom - be.top + 16, borderRadius: 14,
                boxShadow: `0 0 ${60 * glow}px rgba(124,183,232,${0.45 * glow}), inset 0 0 0 3px rgba(124,183,232,${0.6 * glow})` }} />}
            <Pulses pts={th} t={t} from={T.amazon - 0.1} to={voEnd(9) - 0.3} every={0.75} />
            <div style={{ position: 'absolute', left: A_END.pill.left + 8, top: A_END.pill.y + 52, display: 'flex', alignItems: 'center', gap: 10, fontSize: 20, fontWeight: 700,
                letterSpacing: '0.12em', color: C.teal, ...kept }}>
                <span style={{ width: 12, height: 12, borderRadius: 6, background: C.teal }} />KEPT SINCE 1994
            </div>
            <div style={{ position: 'absolute', left: 1900, top: 100, fontSize: 68, fontWeight: 800, letterSpacing: '-0.035em', lineHeight: 1.12, whiteSpace: 'nowrap' }}>
                <div style={{ ...q1, color: C.soft, opacity: Number(q1.opacity) * dim }}>How it got the name.</div>
                <div style={q2}>Why it never <span style={{ color: C.lblue }}>let go?</span></div>
            </div>
        </>
    );
}

function Handset({ x, y, o }: { x: number; y: number; o: number }) {
    return (
        <svg style={{ position: 'absolute', left: x, top: y, opacity: o }} width="56" height="56" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M6.6 10.8a15.5 15.5 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.46.57 3.6a1 1 0 0 1-.25 1z" fill={C.lblue} />
        </svg>
    );
}
