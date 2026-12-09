/* Shared pieces for "Where Does It Go? #1" (YouTube W50). Rooms are Leo's (pass 3): warm white and mist (light),
   charcoal and graphite, paper for 1994 only, navy for trace moments only, each with a fine static grain so YouTube's
   encoder can't band a gradient. Motion follows W46's lessons and Leo's pass-3 rules: ease-out curves only (the
   cubic-bezier(0.16, 1, 0.3, 1) family), sub-pixel transforms on their own layers, a slow push-in on every held shot,
   text enters with opacity and at most 12 px. */
import type { CSSProperties, ReactNode } from 'react';
import { AbsoluteFill } from 'remotion';
import { clamp, prog } from '../../lib/anim';

export const W = 1920, H = 1080;
export type Room = 'warm' | 'mist' | 'white' | 'char' | 'graph' | 'paper' | 'navy';

const BG: Record<Room, string> = {
    warm: 'radial-gradient(90% 80% at 30% 20%, rgba(255,255,255,0.9) 0%, rgba(255,255,255,0) 70%), #F7F5F0',
    mist: 'radial-gradient(90% 80% at 30% 20%, rgba(255,255,255,0.7) 0%, rgba(255,255,255,0) 70%), #E7E9EE',
    white: '#FFFFFF',
    char: 'radial-gradient(80% 70% at 30% 15%, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0) 70%), #17181C',
    graph: 'radial-gradient(80% 70% at 30% 15%, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0) 70%), #2A2D34',
    paper: 'radial-gradient(80% 70% at 30% 20%, rgba(255,255,255,0.6) 0%, rgba(255,255,255,0) 70%), #F4EFE6',
    navy: 'radial-gradient(60% 55% at 50% 38%, rgba(28,109,182,0.10) 0%, rgba(28,109,182,0) 100%), #0B1220',
};
export const DARK: Record<Room, boolean> = { warm: false, mist: false, white: false, char: true, graph: true, paper: false, navy: true };
/** The rooms split Leo measures (by screen time): light, charcoal, paper, navy. */
export const KIND: Record<Room, 'light' | 'charcoal' | 'paper' | 'navy'> = { warm: 'light', mist: 'light', white: 'light', char: 'charcoal', graph: 'charcoal', paper: 'paper', navy: 'navy' };
const GRAIN: Record<Room, number> = { warm: 0.05, mist: 0.05, white: 0.03, char: 0.07, graph: 0.07, paper: 0.06, navy: 0.08 };

/** Ease-out (0.16, 1, 0.3, 1)-like: fast start, long soft landing, no overshoot. */
export const out = (x: number) => 1 - Math.pow(1 - clamp(x), 4);
/** Smoothstep: starts and ends at rest. */
export const smooth = (x: number) => { const k = clamp(x); return k * k * (3 - 2 * k); };
/** Eased 0 → 1 over [a, a + d]. */
export const ease = (t: number, a: number, d = 0.5) => out(prog(t, a, a + d));
/** A sub-pixel transform on its own layer (no rounding to whole pixels on slow moves). */
export const T = (x: number, y: number, s = 1, r = 0) => `translate3d(${x}px, ${y}px, 0) scale(${s}) rotate(${r + 0.02}deg)`;
export function fx(o = 1, x = 0, y = 0, s = 1, r = 0): CSSProperties {
    return { opacity: o, visibility: o <= 0.001 ? 'hidden' : 'visible', transform: T(x, y, s, r), willChange: 'transform, opacity', backfaceVisibility: 'hidden' };
}
/** An element entering: opacity in, a 12 px rise (or a slide from dx), ease-out. */
export const enter = (t: number, a: number, d = 0.5, dy = 12, dx = 0): CSSProperties => {
    const q = prog(t, a, a + d), k = out(q);
    return fx(smooth(q * 1.5), (1 - k) * dx, (1 - k) * dy);
};
/** 1 → 0 over [b, b + d]. */
export const leave = (t: number, b: number, d = 0.3) => 1 - smooth(prog(t, b, b + d));

/** Hook variables for a data-o element (opacity + lift) and a data-draw path (1 hidden … 0 drawn). */
export const hookIn = (t: number, name: string, a: number, d = 0.5, dy = 12): Record<string, number | string> => {
    const q = prog(t, a, a + d), k = out(q);
    return { [`--o-${name}`]: smooth(q * 1.5), [`--y-${name}`]: `${((1 - k) * dy).toFixed(3)}px` };
};
export const hookOff = (name: string): Record<string, number | string> => ({ [`--o-${name}`]: 0 });
export const draw = (t: number, name: string, a: number, d = 0.6) => ({ [`--draw-${name}`]: 1 - out(prog(t, a, a + d)) });
/** A name written left to right (data-clipx): the right edge of the clip moves as a pen would. */
export const write = (t: number, name: string, a: number, d = 0.55) => ({ [`--clipx-${name}`]: `${((1 - smooth(prog(t, a, a + d))) * 100).toFixed(2)}%` });

function Grain({ strength }: { strength: number }) {
    return (
        <svg aria-hidden="true" style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: strength, mixBlendMode: 'overlay', pointerEvents: 'none' }}>
            <filter id="w50-grain" x="0" y="0" width="100%" height="100%">
                <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="50" stitchTiles="stitch" />
                <feColorMatrix type="saturate" values="0" />
            </filter>
            <rect width="100%" height="100%" filter="url(#w50-grain)" />
        </svg>
    );
}

export function RoomBg({ room, opacity = 1 }: { room: Room; opacity?: number }) {
    return (
        <AbsoluteFill style={{ background: BG[room], opacity }}>
            <Grain strength={GRAIN[room]} />
        </AbsoluteFill>
    );
}

/** A scene: its room laid down over the 0.3 s lap (a cover, no double exposure), the content fading in on top,
    and the whole stage on a slow push-in (Leo: 2-4 %, so a held frame is never frozen). `dur` is the scene length. */
export function Stage({ t, dur, room, push = 0.03, origin = '50% 50%', vars, children }: {
    t: number; dur: number; room: Room; push?: number; origin?: string; vars?: Record<string, number | string>; children: ReactNode;
}) {
    const cover = smooth(prog(t, 0, 0.3));
    const o = smooth(prog(t, 0.08, 0.36));
    const s = 1 + push * smooth(prog(t, 0, Math.max(1, dur)));
    return (
        <AbsoluteFill style={{ color: DARK[room] ? '#FFFFFF' : '#17181C', ...(vars as CSSProperties) }}>
            <RoomBg room={room} opacity={cover} />
            <AbsoluteFill style={{ opacity: o, transform: `scale(${s.toFixed(5)})`, transformOrigin: origin, willChange: 'transform, opacity' }}>{children}</AbsoluteFill>
        </AbsoluteFill>
    );
}
