/* Small moving parts shared by parts B-F: threads that draw and carry pulses, typing, labels. World coordinates;
   every value is a function of time. */
import type { CSSProperties, ReactNode } from 'react';
import { prog } from '../../lib/anim';
import { back, bez, bezPath, C, ease, jit, lerp, smooth, type P } from './world';

/** A cubic thread a → b with an S-shaped pull (bend) and optional fixed controls; draws on over [a0, a0 + d]. */
export function curve(a: P, b: P, bend = 60): [P, P, P, P] {
    return [a, [lerp(a[0], b[0], 0.4), a[1] - bend], [lerp(a[0], b[0], 0.6), b[1] + bend], b];
}
export function Thread({ pts, draw, color = C.blue, width = 7, opacity = 1, end }: {
    pts: [P, P, P, P]; draw: number; color?: string; width?: number; opacity?: number; end?: 'home' | 'dead' | 'arrive';
}) {
    if (draw <= 0 || opacity <= 0) return null;
    const [x, y] = pts[3];
    const endC = end === 'home' ? C.teal : end === 'dead' ? C.red : color;
    return (
        <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity }} width="1" height="1" aria-hidden="true">
            <path d={bezPath(...pts)} stroke={color} strokeWidth={width} strokeLinecap="round" fill="none" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - draw} />
            {end && draw > 0.98 && <circle cx={x} cy={y} r={width * 1.6} fill={endC} stroke={C.navy} strokeWidth={4} />}
        </svg>
    );
}
/** Pulses running along a thread from `from` (one every `every` s) while `on` is between 0 and 1. */
export function Pulses({ pts, t, from, to, every = 0.9, dur = 0.9, on = 1, color = '#FFFFFF' }: {
    pts: [P, P, P, P]; t: number; from: number; to: number; every?: number; dur?: number; on?: number; color?: string;
}) {
    if (t < from || t > to + dur || on <= 0) return null;
    const dots: ReactNode[] = [];
    for (let s = from; s <= Math.min(t, to); s += every) {
        const u = (t - s) / dur;
        if (u < 0 || u > 1) continue;
        const [x, y] = bez(...pts, smooth(u));
        dots.push(<circle key={s} cx={x} cy={y} r={8} fill={color} opacity={on * Math.sin(Math.PI * u)} style={{ filter: 'drop-shadow(0 0 10px rgba(124,183,232,0.9))' }} />);
    }
    return <svg style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }} width="1" height="1" aria-hidden="true">{dots}</svg>;
}

/** How many characters of `text` are typed at t, typed between a and b with a human rhythm. */
export function typed(t: number, text: string, a: number, b: number, seed = 5) {
    let c = 0;
    for (let i = 0; i < text.length; i++) if (t >= lerp(a, b, (i + 0.3 + 0.3 * jit(i, seed)) / text.length)) c = i + 1;
    return text.slice(0, c);
}

/** A thing that pops into place (scale with a little overshoot) and fades; optional exit. */
export function pop(t: number, a: number, d = 0.4, out?: number, outD = 0.35): CSSProperties {
    const k = prog(t, a, a + d);
    const o = Math.min(1, k * 2) * (out === undefined ? 1 : 1 - smooth(prog(t, out, out + outD)));
    return { opacity: o, transform: `scale(${(0.6 + 0.4 * back(k, 1.5)).toFixed(4)})` };
}
/** Rises into place and fades in; optional exit. */
export function rise(t: number, a: number, d = 0.45, dy = 18, out?: number, outD = 0.35): CSSProperties {
    const k = ease(t, a, d);
    const o = k * (out === undefined ? 1 : 1 - smooth(prog(t, out, out + outD)));
    return { opacity: o, transform: `translateY(${((1 - k) * dy).toFixed(2)}px)` };
}

/** A small caps label (kicker) on navy. */
export const kicker: CSSProperties = { fontSize: 18, fontWeight: 700, letterSpacing: '0.16em', color: C.lblue };

/** A domain pill placed by its left edge and vertical centre. */
export function DomainPill({ x, y, text, style, tone = 'dark', size = 30, children }: {
    x: number; y: number; text: ReactNode; style?: CSSProperties; tone?: 'dark' | 'light' | 'ghost'; size?: number; children?: ReactNode;
}) {
    const bg = tone === 'light' ? C.white : tone === 'ghost' ? 'rgba(26,35,48,0.6)' : '#1A2330';
    const fg = tone === 'light' ? C.ink : C.white;
    return (
        <div style={{ position: 'absolute', left: x, top: y - size, height: size * 2, display: 'flex', alignItems: 'center', gap: size * 0.3, padding: `0 ${size * 0.7}px`, borderRadius: size,
            background: bg, color: fg, border: tone === 'light' ? 'none' : `2px solid ${C.blue}`, boxShadow: '0 16px 36px rgba(0,0,0,0.35)', fontSize: size, fontWeight: 500,
            letterSpacing: '-0.01em', whiteSpace: 'nowrap', transformOrigin: '0 50%', boxSizing: 'border-box', ...style }}>
            {text}{children}
        </div>
    );
}
/** The width a domain pill takes (Inter Medium is about 0.56 em a character), for aiming threads at its ends. */
export const pillW = (text: string, size = 30) => text.length * size * 0.56 + size * 1.4 + 4;

/** A padlock (kept, secure): teal by default. */
export function Padlock({ x, y, s = 1, color = C.teal, style }: { x: number; y: number; s?: number; color?: string; style?: CSSProperties }) {
    return (
        <svg style={{ position: 'absolute', left: x - 14 * s, top: y - 18 * s, overflow: 'visible', ...style }} width={28 * s} height={36 * s} viewBox="0 0 28 36" aria-hidden="true">
            <path d="M7 15V10a7 7 0 0 1 14 0v5" stroke={color} strokeWidth="4" fill="none" strokeLinecap="round" />
            <rect x="2" y="14" width="24" height="20" rx="5" fill={color} />
            <circle cx="14" cy="24" r="3" fill={C.navy} />
        </svg>
    );
}
