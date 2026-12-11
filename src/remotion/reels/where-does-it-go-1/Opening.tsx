/* Part A · the trick (script v3, beats 1-4), one continuous shot.
   A browser opens a new tab; relentless.com types in on her words; Enter; the redirect plays out in the address bar
   (301, then 302) and Amazon paints. "Not a glitch": the picture glitches for a breath, then holds. The camera pulls back:
   the browser becomes an object in the navy world, the typed name lifts out of its address bar, and the thread draws
   from the name to Amazon's door, a pulse running along it while the years roll from 1994 to 2026. The question
   builds word by word; then the camera tracks left along the thread to the series title and 1994, where part B begins.
   No cuts: every element stays in one world and moves. */
import type { CSSProperties } from 'react';
import { AbsoluteFill } from 'remotion';
import { prog, useTime } from '../../lib/anim';
import { voEnd, word, wordEnd } from './timeline';
import { AmazonLogo, back, bez, bezPath, C, CHECKED, ease, FONT, inOut, jit, lerp, out, out3, Pill, smooth, type P } from './world';

// ---------------------------------------------------------------- timing, from her words
const T = {
    tab: word(1, 'new') - 0.15,
    typeA: word(1, 'type') + 0.05, // the hook: typing starts on "Type"
    typeB: wordEnd(1, 'com') - 0.05,
    enter: word(1, 'enter'),
    amazon: word(2, 'amazon'),
    glitch: word(3, 'glitch'),
    owns: word(3, 'owns'),
    pointed: word(3, 'pointed'),
    thirty: word(3, 'thirty'),
    yearsEnd: voEnd(3),
    why: word(4, 'why'),
    biggest: word(4, 'biggest'),
    hang: word(4, 'hang'),
    word: word(4, 'word'),
    never: word(4, 'never'),
    qEnd: voEnd(4),
};
const HOP1 = T.enter + 0.3; // 301 → https://relentless.com
const HOP2 = T.enter + 0.68; // 302 → https://www.amazon.com
const PAINT = T.enter + 1.0; // Amazon's page paints
const PB = T.glitch + 0.35; // the camera starts to pull back
const PB_D = 1.5;
const SETTLED = PB + PB_D - 0.2; // the browser has become a thing in the world
const PAN = T.qEnd + 0.15; // the camera tracks left to the title
const PAN_D = 2.4;
const PAN_X = 1150;

const URL = 'relentless.com';
const typedCount = (t: number) => {
    // 14 characters over her words, with a human, uneven rhythm (deterministic)
    const n = URL.length;
    let c = 0;
    for (let i = 0; i < n; i++) {
        const at = lerp(T.typeA, T.typeB, (i + 0.5 * jit(i, 3) * 0.6 + 0.3) / n);
        if (t >= at) c = i + 1;
    }
    return c;
};

// ---------------------------------------------------------------- the browser (local coords: 1600 x 900)
export const BW = 1600, BH = 900, TOP = 52, BAR = 56;

function Chrome({ t }: { t: number }) {
    const tabIn = ease(t, T.tab, 0.45);
    const loading = t >= T.enter && t < PAINT;
    const title = t < T.enter ? 'New Tab' : t < PAINT ? URL : 'Amazon.com';
    const plusPress = 1 - 0.18 * Math.sin(Math.PI * prog(t, T.tab - 0.25, T.tab - 0.05));
    return (
        <div style={{ position: 'absolute', left: 0, top: 0, width: BW, height: TOP, background: C.chrome, borderRadius: '18px 18px 0 0' }}>
            {[0, 1, 2].map((i) => <div key={i} style={{ position: 'absolute', left: 22 + i * 22, top: 20, width: 12, height: 12, borderRadius: 6, background: '#C9CED6' }} />)}
            {/* the tab that was already open */}
            <div style={{ position: 'absolute', left: 100, top: 12, width: 220, height: 40, borderRadius: '10px 10px 0 0', background: tabIn > 0.5 ? 'transparent' : '#FFFFFF',
                fontSize: 16, color: C.ink2, display: 'flex', alignItems: 'center', paddingLeft: 16, boxSizing: 'border-box' }}>Untitled</div>
            {/* the new tab */}
            <div style={{ position: 'absolute', left: 326, top: 12, width: 240 * tabIn, height: 40, overflow: 'hidden', borderRadius: '10px 10px 0 0', background: '#FFFFFF', opacity: tabIn > 0 ? 1 : 0 }}>
                <div style={{ position: 'absolute', left: 16, top: 12, width: 16, height: 16, borderRadius: 8, border: `2px solid ${loading ? C.blue : '#B4BCC8'}`,
                    borderTopColor: loading ? 'transparent' : undefined, transform: `rotate(${(t * 720) % 360}deg)`, boxSizing: 'border-box' }} />
                <div style={{ position: 'absolute', left: 42, top: 10, fontSize: 16, color: C.ink, whiteSpace: 'nowrap' }}>{title}</div>
            </div>
            <div style={{ position: 'absolute', left: 326 + 240 * tabIn + 10, top: 18, fontSize: 24, lineHeight: '24px', color: C.ink2, transform: `scale(${plusPress})` }}>+</div>
        </div>
    );
}

/** The address bar: empty on a new tab, then the URL hop by hop, each change sliding in. */
function Omnibox({ t }: { t: number }) {
    const states: [number, string, boolean][] = [[T.enter, 'relentless.com', false], [HOP1, 'https://relentless.com', true], [HOP2, 'https://www.amazon.com', true]];
    let cur = -1;
    states.forEach(([a], i) => { if (t >= a) cur = i; });
    const k = cur >= 0 ? ease(t, states[cur][0], 0.22) : 1;
    return (
        <div style={{ position: 'absolute', left: 0, top: TOP, width: BW, height: BAR, background: '#FFFFFF', borderBottom: `1px solid ${C.line}` }}>
            <div style={{ position: 'absolute', left: 24, top: 14, fontSize: 22, lineHeight: '28px', color: '#9AA3AF', letterSpacing: 18 }}>‹›</div>
            <div style={{ position: 'absolute', left: 96, top: 16, width: 18, height: 18, borderRadius: 9, border: '2.5px solid #9AA3AF', borderRightColor: 'transparent', boxSizing: 'border-box' }} />
            <div style={{ position: 'absolute', left: 140, top: 9, width: 1300, height: 38, borderRadius: 19, background: '#F1F3F6', overflow: 'hidden' }}>
                {cur < 0 ? (
                    <div style={{ position: 'absolute', left: 22, top: 8, fontSize: 18, color: '#9AA3AF' }}>Search or type a URL</div>
                ) : (
                    <div style={{ position: 'absolute', left: 22, top: 8, fontSize: 18, fontWeight: 500, color: C.ink, opacity: k, transform: `translateY(${(1 - k) * 10}px)`, display: 'flex', gap: 10, alignItems: 'center' }}>
                        {states[cur][2] && <Lock />}
                        <span data-omni="">{states[cur][1]}</span>
                    </div>
                )}
            </div>
        </div>
    );
}
export const Icon = ({ kind }: { kind: string }) => (
    <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="#8A94A3" strokeWidth="2">
        {kind === 'globe' ? <><circle cx="10" cy="10" r="8" /><path d="M2 10h16M10 2c3 3 3 13 0 16M10 2c-3 3-3 13 0 16" /></> : <><circle cx="8.5" cy="8.5" r="6" /><path d="M13 13l5 5" strokeLinecap="round" /></>}
    </svg>
);
export const Lock = () => (
    <svg width="14" height="18" viewBox="0 0 14 18" aria-hidden="true"><rect x="1" y="7" width="12" height="10" rx="2.5" fill="#6B7280" /><path d="M4 7V5a3 3 0 0 1 6 0v2" stroke="#6B7280" strokeWidth="2" fill="none" /></svg>
);

/** The new tab page: one search box, typed into on her words, with the suggestions a browser shows. */
function NewTab({ t }: { t: number }) {
    const gone = 1 - ease(t, T.enter + 0.05, 0.2, smooth);
    if (gone <= 0) return null;
    const n = typedCount(t);
    const typing = t >= T.typeA - 0.3 && t < T.enter;
    const focus = ease(t, T.typeA - 0.5, 0.3);
    const blink = typing && n < URL.length ? 1 : Math.cos(t * Math.PI * 2.2) > -0.2 ? 1 : 0;
    const drop = n >= 4 && t < T.enter ? ease(t, T.typeA + (T.typeB - T.typeA) * 0.35, 0.25) : 0;
    const press = t >= T.enter - 0.06 ? 1 : 0;
    const key = ease(t, T.enter - 0.55, 0.3) * (1 - ease(t, T.enter + 0.35, 0.25));
    const boxY = 300;
    return (
        <div style={{ position: 'absolute', left: 0, top: TOP + BAR, width: BW, height: BH - TOP - BAR, opacity: gone }}>
            <div style={{ position: 'absolute', left: 440, top: boxY, width: 720, height: 64, borderRadius: drop > 0 ? '32px 32px 0 0' : 32, background: '#FFFFFF',
                boxShadow: `0 ${4 + 10 * focus}px ${10 + 24 * focus}px rgba(16,24,40,${0.08 + 0.1 * focus}), 0 0 0 1px rgba(16,24,40,${0.12 - 0.04 * focus})`,
                display: 'flex', alignItems: 'center', paddingLeft: 30, boxSizing: 'border-box', fontSize: 26 }}>
                {n > 0 && <span style={{ color: C.ink, fontWeight: 500 }}>{URL.slice(0, n)}</span>}
                {focus > 0.5 && <span style={{ width: 2.5, height: 30, marginLeft: n > 0 ? 2 : 0, marginRight: n > 0 ? 0 : 4, background: C.blue, opacity: blink }} />}
                {n === 0 && <span style={{ color: '#9AA3AF', fontWeight: 400 }}>Search or type a URL</span>}
            </div>
            {drop > 0 && (
                <div style={{ position: 'absolute', left: 440, top: boxY + 64, width: 720, height: 112 * drop, overflow: 'hidden', background: '#FFFFFF', borderRadius: '0 0 28px 28px',
                    boxShadow: '0 22px 34px rgba(16,24,40,0.16), 0 0 0 1px rgba(16,24,40,0.08)' }}>
                    {[['globe', URL], ['search', `${URL} – Search`]].map(([icon, label], i) => (
                        <div key={i} style={{ height: 52, display: 'flex', alignItems: 'center', gap: 18, paddingLeft: 30, fontSize: 21, color: C.ink, background: i === 0 ? '#F3F6FA' : '#FFFFFF', fontWeight: i === 0 ? 500 : 400 }}>
                            <Icon kind={icon} />
                            {label}
                        </div>
                    ))}
                </div>
            )}
            {/* the Enter key, pressed on "enter" */}
            {key > 0 && (
                <div style={{ position: 'absolute', left: 1190, top: boxY - 4, opacity: key, transform: `translateY(${(1 - key) * 16 + press * 5}px)` }}>
                    <div style={{ width: 150, height: 72, borderRadius: 14, background: '#FFFFFF', boxShadow: press ? '0 2px 0 #C3CAD5, 0 4px 10px rgba(16,24,40,0.10)' : '0 7px 0 #C3CAD5, 0 12px 22px rgba(16,24,40,0.16)',
                        display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontSize: 24, fontWeight: 600, color: C.ink }}>enter <span style={{ fontSize: 26 }}>⏎</span></div>
                </div>
            )}
        </div>
    );
}

/** Loading: the bar runs, the hops stack up under the address bar, then Amazon's page paints. */
function Load({ t }: { t: number }) {
    const vp: CSSProperties = { position: 'absolute', left: 0, top: TOP + BAR, width: BW, height: BH - TOP - BAR, overflow: 'hidden' };
    const bar = t < T.enter ? 0 : Math.min(1, prog(t, T.enter, T.enter + 0.35) * 0.4 + prog(t, T.enter + 0.35, PAINT) * 0.6);
    const barO = 1 - ease(t, PAINT + 0.1, 0.25);
    const paint = ease(t, PAINT, 0.35, out3);
    const hero = ease(t, T.amazon - 0.32, 0.55, (x) => back(x, 1.3));
    const hops: [number, string, string][] = [[HOP1, '301', 'https://relentless.com'], [HOP2, '302', 'https://www.amazon.com']];
    const hopsOut = 1 - ease(t, PB + 0.4, 0.4); // they become the marks on the thread
    return (
        <div style={vp}>
            {paint > 0 && (
                <div style={{ position: 'absolute', inset: 0, opacity: paint }}>
                    <div style={{ position: 'absolute', left: 0, top: 0, width: BW, height: 64, background: C.surf, display: 'flex', alignItems: 'center', paddingLeft: 34 }}>
                        <AmazonLogo w={110} style={{ marginTop: 8 }} />
                        <div style={{ marginLeft: 40, width: 760, height: 38, borderRadius: 8, background: '#FFFFFF', opacity: 0.92 }} />
                    </div>
                    <div style={{ position: 'absolute', left: 0, top: 64, width: BW, height: 380, background: 'linear-gradient(180deg, #1A2431, #151C25)', overflow: 'hidden' }}>
                        <div style={{ position: 'absolute', left: BW / 2 - 230, top: 120, transform: `scale(${0.6 + 0.4 * hero})`, opacity: Math.min(1, hero * 1.6), transformOrigin: '230px 60px' }}>
                            <AmazonLogo w={460} />
                        </div>
                    </div>
                    {[0, 1, 2, 3, 4].map((i) => {
                        const k = ease(t, PAINT + 0.15 + i * 0.07, 0.35);
                        const sh = (t * 0.6 + i * 0.13) % 1;
                        return (
                            <div key={i} style={{ position: 'absolute', left: 64 + i * 300, top: 480 + (1 - k) * 20, width: 272, height: 250, borderRadius: 16, opacity: k,
                                background: `linear-gradient(100deg, #EEF1F5 ${sh * 100 - 20}%, #F7F9FB ${sh * 100}%, #EEF1F5 ${sh * 100 + 20}%)` }} />
                        );
                    })}
                </div>
            )}
            {bar > 0 && <div style={{ position: 'absolute', left: 0, top: 0, height: 4, width: BW * bar, background: C.blue, opacity: barO }} />}
            {hops.map(([a, code, to], i) => {
                const k = ease(t, a, 0.3);
                if (k <= 0 || hopsOut <= 0) return null;
                return (
                    <div key={code} style={{ position: 'absolute', left: 150, top: (paint > 0 ? 92 : 18) + i * 54, opacity: k * hopsOut, transform: `translateX(${(1 - k) * -24}px)`,
                        display: 'flex', alignItems: 'center', gap: 12, height: 44, padding: '0 18px 0 8px', borderRadius: 22, background: 'rgba(255,255,255,0.96)',
                        boxShadow: '0 8px 22px rgba(16,24,40,0.18)', fontSize: 19, color: C.ink }}>
                        <span style={{ padding: '4px 10px', borderRadius: 14, background: C.blue, color: '#FFFFFF', fontWeight: 700, fontSize: 17 }}>{code}</span>
                        <span style={{ color: C.ink2 }}>→</span><span style={{ fontWeight: 500 }}>{to}</span>
                    </div>
                );
            })}
        </div>
    );
}

/** A mouse pointer: someone opens the tab (clicks "+"), clicks into the search box, then lets go while typing. */
function Cursor({ t }: { t: number }) {
    const keys: [number, number, number][] = [[0, 1180, 640], [T.tab - 0.45, 1180, 640], [T.tab - 0.15, 340, 28], [T.typeA - 0.85, 340, 28], [T.typeA - 0.45, 700, 436], [T.typeA + 0.4, 700, 436], [T.typeA + 1.0, 980, 600]];
    let x = keys[0][1], y = keys[0][2];
    for (let i = 1; i < keys.length; i++) {
        const [a, x1, y1] = keys[i], [a0, x0, y0] = keys[i - 1];
        if (t >= a0) { const k = inOut(prog(t, a0, a)); x = lerp(x0, x1, k); y = lerp(y0, y1, k); }
    }
    const click = (c: number) => 1 - 0.18 * Math.sin(Math.PI * prog(t, c, c + 0.16));
    const sc = click(T.tab - 0.15) * click(T.typeA - 0.45);
    const o = ease(t, 0.2, 0.3) * (1 - ease(t, T.typeA + 0.9, 0.3));
    if (o <= 0) return null;
    return (
        <svg style={{ position: 'absolute', left: x, top: y, opacity: o, transform: `scale(${sc})`, transformOrigin: '0 0', filter: 'drop-shadow(0 3px 4px rgba(0,0,0,0.3))' }} width="30" height="40" viewBox="0 0 30 40" aria-hidden="true">
            <path d="M2 2 L2 32 L10 25 L15 37 L20 35 L15 23 L26 23 Z" fill="#111827" stroke="#FFFFFF" strokeWidth="2.5" strokeLinejoin="round" />
        </svg>
    );
}

// ---------------------------------------------------------------- the world around it
/** Far off in the dark, revealed as the camera pulls back: real typos of "amazon". Every one is held by Amazon
    Technologies and lands on www.amazon.com (RDAP + trace, 2026-12-10, fact-check-claude.md), so a viewer who tries
    one finds Amazon. They drift at their own depth. */
const FAR: [string, number, number, number][] = [
    ['amzon.com', 1500, 150, 0.45], ['amazoon.com', 1760, 900, 0.6], ['amaon.com', 760, 960, 0.35], ['amazn.com', 2050, 330, 0.5],
    ['anazon.com', 980, 110, 0.3], ['amaozn.com', 1720, 1010, 0.4], ['amazonn.com', 2200, 760, 0.55], ['amazom.com', 120, 980, 0.3],
    ['amzaon.com', -420, 170, 0.35], ['amozon.com', -760, 940, 0.5], ['amazno.com', -260, 1010, 0.45],
];

function Thread({ t, a, b, draw, opacity = 1 }: { t: number; a: P; b: P; draw: number; opacity?: number }) {
    const p1: P = [a[0] + (b[0] - a[0]) * 0.35, a[1] - 70], p2: P = [a[0] + (b[0] - a[0]) * 0.62, b[1] + 80];
    // the pulse: Amazon's door, still being pointed at
    const pulseOn = smooth(prog(t, T.pointed - 0.1, T.pointed + 0.3)) * (1 - ease(t, PAN + 0.4, 0.5));
    const u = ((t - T.pointed) / 1.35) % 1;
    const [px, py] = bez(a, p1, p2, b, Math.max(0, u));
    // the years ride the line from 1994 to 2026 on "for more than thirty years"
    const yk = smooth(prog(t, T.thirty - 0.55, T.yearsEnd + 0.1));
    const yearO = ease(t, T.thirty - 0.7, 0.3) * (1 - ease(t, T.why + 0.4, 0.4));
    const [yx, yy] = bez(a, p1, p2, b, 0.15 + 0.7 * yk);
    const marks: [number, string][] = [[0.36, '301'], [0.68, '302']];
    return (
        <>
            <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity }} width="1" height="1" aria-hidden="true">
                <path d={bezPath(a, p1, p2, b)} stroke={C.blue} strokeWidth={7} strokeLinecap="round" fill="none" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - draw} />
                {pulseOn > 0 && t >= T.pointed && <circle cx={px} cy={py} r={9} fill="#FFFFFF" opacity={pulseOn * Math.sin(Math.PI * u)} style={{ filter: 'drop-shadow(0 0 10px rgba(124,183,232,0.9))' }} />}
            </svg>
            {marks.map(([u0, code], i) => {
                const k = ease(t, Math.max(T.owns - 0.1, SETTLED) + 0.15 + u0 * 0.8, 0.35, (x) => back(x, 1.4));
                const [mx, my] = bez(a, p1, p2, b, u0);
                return k > 0 ? (
                    <div key={code} style={{ position: 'absolute', left: mx - 34, top: my - 20, width: 68, height: 40, borderRadius: 20, background: C.blue, border: '2px solid #4D93D6',
                        color: '#FFFFFF', fontSize: 19, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center', opacity: Math.min(1, k) * opacity,
                        transform: `scale(${k})` }}>{code}</div>
                ) : null;
            })}
            {yearO > 0 && (
                <div style={{ position: 'absolute', left: yx - 60, top: yy - 86, width: 120, textAlign: 'center', fontSize: 40, fontWeight: 700, color: '#FFFFFF', opacity: yearO,
                    fontVariantNumeric: 'tabular-nums', letterSpacing: '-0.02em' }}>{Math.round(lerp(1994, 2026, yk))}</div>
            )}
        </>
    );
}

// ---------------------------------------------------------------- the shot
export function Opening() {
    const t = useTime();
    // camera: the browser fills the frame, then the camera pulls back and the browser becomes a thing in the world
    const pb = ease(t, PB, PB_D, inOut);
    const grow = 1 + 0.07 * smooth(prog(t, T.biggest - 0.1, T.biggest + 0.7));
    const push = 1 + 0.025 * smooth(prog(t, 0, PB)); // a slow push while she types
    const s = lerp(1, 0.34, pb) * grow * (pb < 1 ? lerp(push, 1, pb) : 1);
    const pan = PAN_X * ease(t, PAN, PAN_D, inOut);
    const cx = lerp(960, 1380, pb) + pan, cy = lerp(540, 515, pb);
    const enterIn = ease(t, 0, 0.55);
    // "Not a glitch": three frames of split colour and a slice offset, then it holds
    const gl = t >= T.glitch - 0.02 && t < T.glitch + 0.1;
    const glX = gl ? Math.round(jit(Math.floor(t * 60), 9) * 10) : 0;

    // the typed name lifts out of the address bar and lands left of the browser
    const lift = ease(t, PB + 0.15, 1.25, inOut);
    const barX = cx + (140 + 22 - BW / 2) * s, barY = cy + (TOP + BAR / 2 - BH / 2) * s;
    const pillX = lerp(barX, 330, lift) + pan, pillY = lerp(barY, 540, lift);
    const pillS = lerp(0.53 * s, 1, lift);
    const pillO = smooth(prog(t, PB + 0.15, PB + 0.4));
    // the thread: from the name to Amazon's door (the browser's left edge, wherever the camera has it)
    const a: P = [330 + 310 + pan, 540];
    const b: P = [cx - (BW / 2) * s - 6, cy];
    const draw = ease(t, Math.max(T.owns - 0.1, SETTLED), 0.9, out3);
    // the record: who holds the name
    const rec = ease(t, Math.max(T.owns + 0.05, SETTLED - 0.1), 0.45) * (1 - ease(t, T.why - 0.25, 0.35));
    // the question, word by word
    const q: [string, number][] = [['Why', T.why - 0.05], ['keep', T.hang - 0.05], ['a word', T.word - 0.08], ['it', T.never - 0.25], ['never used?', T.never - 0.12]];
    const qO = 1 - ease(t, PAN + 1.0, 0.6); // the whole question holds ~2 s after its last word
    // part B's door: the thread runs on to the left, to 1994 and the series title
    const back1: P = [330 + pan, 540], back2: P = [-820 + pan, 600];
    const backDraw = ease(t, PAN + 0.05, PAN_D * 0.9, inOut);
    const ttl = (i: number) => ease(t, PAN + 0.9 + i * 0.035, 0.5, out);
    const reveal = smooth(prog(t, PB + 0.3, PB + PB_D));
    const nodeO = 1 - ease(t, word(8, 'picked'), 0.6); // 1994 has served once the camera leaves part B
    return (
        <AbsoluteFill style={{ fontFamily: FONT, color: C.white, overflow: 'visible' }}>

            {/* far names, revealed by the pull-back, drifting at their depth */}
            {FAR.map(([name, x, y, d], i) => (
                <div key={i} style={{ position: 'absolute', left: x + pan * d + (1 - reveal) * (x - 960) * 0.4, top: y + (1 - reveal) * (y - 540) * 0.4, fontSize: 18 + d * 16, fontWeight: 500,
                    color: C.lblue, opacity: reveal * (0.07 + d * 0.12) * (1 - 0.5 * ease(t, PAN, PAN_D)), whiteSpace: 'nowrap', filter: d < 0.4 ? 'blur(1px)' : undefined }}>{name}</div>
            ))}

            {/* the browser */}
            <div style={{ position: 'absolute', left: cx - BW / 2, top: cy - BH / 2, width: BW, height: BH, transform: `translateX(${glX}px) scale(${s * (0.94 + 0.06 * enterIn)})`,
                transformOrigin: '50% 50%', opacity: enterIn, borderRadius: 18, overflow: 'hidden', background: '#FFFFFF',
                boxShadow: `0 ${30 + 40 * pb}px ${80 + 60 * pb}px rgba(0,0,0,${0.35 + 0.2 * pb})${pb > 0.6 ? `, 0 0 ${120 * grow - 100}px rgba(124,183,232,${0.18 * (grow - 1) / 0.07})` : ''}`,
                filter: gl ? 'drop-shadow(6px 0 0 rgba(229,72,77,0.85)) drop-shadow(-6px 0 0 rgba(124,183,232,0.85))' : undefined }}>
                <Chrome t={t} />
                <Omnibox t={t} />
                <NewTab t={t} />
                <Load t={t} />
                <Cursor t={t} />
            </div>

            {/* the thread to Amazon, and on to 1994 */}
            <Thread t={t} a={a} b={b} draw={draw} opacity={1 - 0.5 * ease(t, PAN + 1.2, 1)} />
            {backDraw > 0 && (
                <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} width="1" height="1" aria-hidden="true">
                    <path d={bezPath(back1, [back1[0] - 400, 500], [back2[0] + 420, 640], back2)} stroke={C.blue} strokeWidth={7} strokeLinecap="round" fill="none"
                        pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - backDraw} />
                </svg>
            )}
            {backDraw > 0.85 && (
                <div style={{ position: 'absolute', left: back2[0] - 14, top: back2[1] - 14, width: 28, height: 28, borderRadius: 14, background: C.navy, border: `5px solid ${C.blue}`, boxSizing: 'border-box', opacity: nodeO,
                    transform: `scale(${back(prog(t, PAN + PAN_D * 0.8, PAN + PAN_D * 0.8 + 0.35), 2)})` }} />
            )}
            {backDraw > 0.85 && (
                <div style={{ position: 'absolute', left: back2[0] - 70, top: back2[1] - 64, width: 140, textAlign: 'center', fontSize: 30, fontWeight: 700, color: C.lblue,
                    opacity: ease(t, PAN + PAN_D * 0.82, 0.3) * nodeO, letterSpacing: '0.04em' }}>1994</div>
            )}

            {/* the record: who holds relentless.com */}
            {rec > 0 && (
                <div style={{ position: 'absolute', left: 330 + pan, top: 372 + (1 - rec) * 14, opacity: rec, padding: '14px 22px 12px', borderRadius: 14,
                    background: 'rgba(21,28,37,0.92)', border: '1px solid rgba(124,183,232,0.25)', fontSize: 18 }}>
                    <div style={{ display: 'flex', gap: 26 }}>
                        <div><div style={{ fontSize: 13, letterSpacing: '0.14em', color: C.lblue, fontWeight: 700 }}>HELD BY</div><div style={{ marginTop: 4, fontWeight: 600 }}>Amazon Technologies, Inc.</div></div>
                        <div><div style={{ fontSize: 13, letterSpacing: '0.14em', color: C.lblue, fontWeight: 700 }}>SINCE</div><div style={{ marginTop: 4, fontWeight: 600 }}>Sep 25, 1994</div></div>
                    </div>
                    {/* the side note: still held, as of the day we checked */}
                    <div style={{ marginTop: 10, paddingTop: 8, borderTop: '1px solid rgba(124,183,232,0.18)', fontSize: 14, color: C.soft }}>Still held today · registry checked {CHECKED}</div>
                </div>
            )}

            {/* the name, lifted out of the address bar */}
            {pillO > 0 && (
                <div style={{ position: 'absolute', left: pillX, top: pillY, transform: `translateY(-50%) scale(${pillS})`, transformOrigin: '0 50%', opacity: pillO }}>
                    <Pill text="relentless.com" size={34} tone="dark" style={{ border: `2px solid ${C.blue}` }} />
                </div>
            )}

            {/* the question */}
            <div style={{ position: 'absolute', left: 330 + pan * 0.45, top: 150, width: 1300, fontSize: 92, fontWeight: 800, letterSpacing: '-0.035em', lineHeight: 1.04, opacity: qO }}>
                {[[0, 1, 2], [3, 4]].map((line, li) => (
                    <div key={li}>
                        {line.map((i) => {
                            const [w, a0] = q[i];
                            const k = ease(t, a0, 0.35);
                            return (
                                <span key={i} style={{ display: 'inline-block', marginRight: '0.24em', opacity: k, transform: `translateY(${(1 - k) * 22}px)`, color: w === 'never used?' ? C.lblue : C.white }}>{w}</span>
                            );
                        })}
                    </div>
                ))}
            </div>

            {/* the series title, waiting on the thread */}
            <div style={{ position: 'absolute', left: -760 + pan, top: 300, opacity: 1 - ease(t, word(5, 'cadabra'), 0.6) }}>
                <div style={{ fontSize: 22, fontWeight: 700, letterSpacing: '0.2em', color: C.lblue, opacity: ttl(0) }}>A SERIES ABOUT FAMOUS DOMAINS</div>
                <div style={{ marginTop: 14, fontSize: 128, fontWeight: 800, letterSpacing: '-0.045em', lineHeight: 1, whiteSpace: 'nowrap' }}>
                    {'Where Does It Go?'.split('').map((ch, i) => (
                        <span key={i} style={{ display: 'inline-block', opacity: ttl(i + 2), transform: `translateY(${(1 - ttl(i + 2)) * 40}px)`, whiteSpace: 'pre' }}>{ch}</span>
                    ))}
                </div>
                <div style={{ marginTop: 18, fontSize: 30, fontWeight: 500, color: C.soft, opacity: ttl(22) }}>#1 · relentless.com</div>
            </div>
        </AbsoluteFill>
    );
}
