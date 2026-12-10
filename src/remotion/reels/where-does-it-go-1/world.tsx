/* The world of "Where Does It Go? #1": one dark navy place (the v2 look Leo preferred) where a single blue thread
   runs from name to name and the camera follows it. Palette, easing, the background and the small shared pieces.
   Every visual is a pure function of time. */
import type { CSSProperties, ReactNode } from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { clamp, prog } from '../../lib/anim';

export const C = {
    navy: '#0B1220', // the world
    surf: '#151C25', // Amazon's dark card
    blue: '#1C6DB6', // the thread
    lblue: '#7CB7E8', // small labels on navy
    white: '#FFFFFF',
    soft: '#B9C6D8', // secondary text on navy
    teal: '#20A795', // kept / lands home
    orange: '#EB6C20', // the clue, once a frame
    red: '#E5484D', // dead ends
    ink: '#181D27',
    ink2: '#535862',
    line: '#E4E7EC',
    chrome: '#EEF1F5', // browser chrome
} as const;
export const FONT = "'Inter', system-ui, sans-serif";
/** The date every live fact on screen was last checked (ownership, traces). On screen as a side note, so "still does"
    is pinned to a day. Re-run the checks within 48 h of the final render and move this date (fact-check-claude.md). */
export const CHECKED = 'Dec 10, 2026';

/** Easing: everything eases out (Leo: ease-out only); camera moves ease in and out. */
export const out = (x: number) => 1 - Math.pow(1 - clamp(x), 4);
export const out3 = (x: number) => 1 - Math.pow(1 - clamp(x), 3);
export const inOut = (x: number) => { const k = clamp(x); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
export const smooth = (x: number) => { const k = clamp(x); return k * k * (3 - 2 * k); };
/** A small overshoot for things that land (a pop, a stamp). */
export const back = (x: number, s = 1.6) => { const k = clamp(x) - 1; return 1 + (s + 1) * k * k * k + s * k * k; };
export const ease = (t: number, a: number, d: number, f: (x: number) => number = out) => f(prog(t, a, a + d));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
/** Deterministic jitter in [-1, 1] for index i (typing rhythm, scattered labels). */
export const jit = (i: number, seed = 1) => { const x = Math.sin(i * 127.1 + seed * 311.7) * 43758.5453; return (x - Math.floor(x)) * 2 - 1; };

/** A point on a cubic Bezier, so things can ride the thread without measuring the DOM. */
export type P = [number, number];
export function bez(p0: P, p1: P, p2: P, p3: P, u: number): P {
    const v = 1 - u;
    return [v * v * v * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u * u * u * p3[0],
        v * v * v * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u * u * u * p3[1]];
}
export const bezPath = (p0: P, p1: P, p2: P, p3: P) => `M${p0[0]} ${p0[1]} C${p1[0]} ${p1[1]} ${p2[0]} ${p2[1]} ${p3[0]} ${p3[1]}`;

/** The world's floor: near-flat navy with one soft pool of light, dithered with fixed noise so the encoder never bands
    or blocks it (the rough cut's dark gradients broke into squares). The light drifts with the camera (parallax). */
export function Floor({ lx = 0.62, ly = 0.42 }: { lx?: number; ly?: number }) {
    return (
        <AbsoluteFill style={{ background: C.navy }}>
            <AbsoluteFill style={{ background: `radial-gradient(1400px 900px at ${(lx * 100).toFixed(2)}% ${(ly * 100).toFixed(2)}%, rgba(28,109,182,0.16), rgba(28,109,182,0) 70%)` }} />
            <AbsoluteFill style={{ backgroundImage: `url(${staticFile('audio/where-does-it-go-1/img/dither.png')})`, backgroundSize: '256px 256px', opacity: 0.05, mixBlendMode: 'overlay' }} />
        </AbsoluteFill>
    );
}

/** Amazon's own reversed logo, on its dark card (never the word typeset in its place). */
export function AmazonLogo({ w, style }: { w: number; style?: CSSProperties }) {
    return <Img src={staticFile('audio/where-does-it-go-1/img/amazon-logo-reversed.svg')} style={{ width: w, height: w * 0.33, display: 'block', ...style }} />;
}

/** A domain pill on navy: Inter Medium, the way every name in the film is set. */
export function Pill({ text, size = 34, style, children, tone = 'light' }: { text: ReactNode; size?: number; style?: CSSProperties; children?: ReactNode; tone?: 'light' | 'dark' }) {
    const dark = tone === 'dark';
    return (
        <div style={{ display: 'inline-flex', alignItems: 'center', gap: size * 0.3, height: size * 2, padding: `0 ${size * 0.7}px`, borderRadius: size,
            background: dark ? '#1A2330' : C.white, color: dark ? C.white : C.ink, boxShadow: '0 18px 40px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.08)',
            fontSize: size, fontWeight: 500, letterSpacing: '-0.01em', whiteSpace: 'nowrap', ...style }}>
            {text}{children}
        </div>
    );
}

/** Where part A leaves things, in world coordinates (part A's last frame is the world's origin view: camera at
    960, 540, zoom 1). Later parts place themselves around these. */
export const A_END = {
    pill: { left: 1480, right: 1790, y: 540 }, // relentless.com, lifted out of the address bar
    browser: { cx: 2530, cy: 515, s: 0.34 * 1.07, w: 1600, h: 900 }, // the browser on Amazon, now a thing in the world
    node1994: [330, 600] as P, // where part B begins
};
export const browserEdge = () => {
    const b = A_END.browser;
    return { left: b.cx - (b.w / 2) * b.s, right: b.cx + (b.w / 2) * b.s, top: b.cy - (b.h / 2) * b.s, bottom: b.cy + (b.h / 2) * b.s };
};
