/* The scenes of "Where Does It Go? #1", one per W50 v3 key frame (frames.gen.tsx), in film order. Each is the
   approved frame plus motion driven by her words (timeline.ts). One primary motion at a time; ease-out only; every
   held shot on a slow push-in (Stage). Motion notes per frame: keyframes.md (pass 3). */
import type { CSSProperties, ReactElement } from 'react';
import { AbsoluteFill } from 'remotion';
import { prog, useTime } from '../../lib/anim';
import { F, ROOM } from './frames.gen';
import { Stage, draw, ease, enter, fx, hookIn, leave, out, smooth, write } from './kit';
import { at, dictWindow, end, sceneOf, voEnd, word, wordEnd } from './timeline';

type FK = keyof typeof F;
type Vars = Record<string, number | string>;

/** A frame's layers, each with an optional move; vars drive the data-o / data-draw / data-clipx hooks. */
function Frame({ k, t, moves = {}, vars = {}, push, origin, hide = [], scene }: {
    k: FK; t: number; moves?: Record<number, CSSProperties>; vars?: Vars; push?: number; origin?: string; hide?: number[]; scene?: string;
}) {
    const s = sceneOf(scene ?? k);
    return (
        <Stage t={t} dur={s.to - s.from} room={ROOM[k]} push={push} origin={origin} vars={vars}>
            {F[k].map((L, i) => (hide.includes(i) ? null : <AbsoluteFill key={i} style={moves[i]}>{L()}</AbsoluteFill>))}
        </Stage>
    );
}
/** Local time helpers: a word's time on the scene clock. */
const local = (k: string) => {
    const s0 = sceneOf(k).from;
    return { W: (n: number, w: string, i = 0) => word(n, w, i) - s0, WE: (n: number, w: string, i = 0) => wordEnd(n, w, i) - s0, A: (n: number) => at(n) - s0, VE: (n: number) => voEnd(n) - s0, E: (n: number) => end(n) - s0 };
};

/* ---------------------------------------------------------------- cold open */
/** The bar arrives, she says "Type relentless dot com": the domain types in on her words; Enter on "Press enter";
    the thread draws and Amazon's card lands on "Amazon". */
export function Hook() {
    const t = useTime(); const L = local('Hook');
    const go = L.W(1, 'press');
    return <Frame k="Hook" t={t} push={0.035} moves={{ 0: enter(t, 0.05, 0.5) }}
        vars={{ ...write(t, 'url', L.W(1, 'relentless') - 0.05, L.WE(1, 'com') - L.W(1, 'relentless') + 0.1), '--o-caret': smooth(prog(t, L.WE(1, 'com'), L.WE(1, 'com') + 0.15)),
            ...draw(t, 't1', go + 0.25, 0.7), ...hookIn(t, 't1end', go + 0.85, 0.3, 0), ...hookIn(t, 'amz', L.W(2, 'amazon') - 0.35, 0.55) }} />;
}

/** The fake-out: the address bar torn into three slices (the approved frame) for 0.1 s, then the slices snap back
    into one bar and the words land. Slice offsets from the frame: [1] +52 px, [2] -20 px; [3] the scan band. */
export function Glitch() {
    const t = useTime();
    const k = out(prog(t, 0.1, 0.28));
    const moves: Record<number, CSSProperties> = { 0: fx(1), 1: fx(1, -52 * k), 2: fx(1, 20 * k), 3: { opacity: 1 - smooth(prog(t, 0.08, 0.16)) } };
    return <Frame k="Glitch" t={t} push={0.02} moves={moves} vars={hookIn(t, 'cap', 0.3, 0.35, 0)} />;
}

export function Since() {
    const t = useTime(); const L = local('Since');
    return <Frame k="Since" t={t} vars={{ ...hookIn(t, 'rec', 0.1, 0.55), ...hookIn(t, 'cap', L.W(3, 'since') - 0.1, 0.5) }} />;
}

export function SeriesTitle() {
    const t = useTime();
    const v: Vars = { ...hookIn(t, 'cap', 0.15, 0.6), ...hookIn(t, 'f9', 1.4, 0.5) };
    ['f0', 'f1', 'f2'].forEach((h, i) => Object.assign(v, hookIn(t, h, 1.9 + i * 0.35, 0.5)));
    return <Frame k="SeriesTitle" t={t} moves={{ 0: enter(t, 0.05, 0.5) }} vars={v} />;
}

/** A chapter card: the thread ties at the knot, the title rises; held ≥ words ÷ 3 + 1 s (3.0 s breath). */
function Chapter({ k }: { k: FK }) {
    const t = useTime();
    return <Frame k={k} t={t} push={0.02} vars={{ ...draw(t, 'ct', 0.05, 0.55), ...hookIn(t, 'ctitle', 0.15, 0.45) }} />;
}
export const Ch1 = () => <Chapter k="Ch1" />;
export const Ch2 = () => <Chapter k="Ch2" />;
export const Ch3 = () => <Chapter k="Ch3" />;
export const Epilogue = () => <Chapter k="Epilogue" />;

/* ---------------------------------------------------------------- chapter 1: the name tag (one object, beats 5-8) */
const tagVars = (n0: number | null, x0: number | null, n1: number | null, x1: number | null, n2: number | null, t: number): Vars => ({
    ...(n0 === null ? {} : write(t, 'n0', n0, 0.6)), ...(x0 === null ? { '--draw-x0': 1 } : draw(t, 'x0', x0, 0.32)),
    ...(n1 === null ? { '--clipx-n1': '100%' } : write(t, 'n1', n1, 0.7)), ...(x1 === null ? { '--draw-x1': 1 } : draw(t, 'x1', x1, 0.32)),
    ...(n2 === null ? { '--clipx-n2': '100%' } : write(t, 'n2', n2, 0.6)),
});

export function Cadabra() {
    const t = useTime(); const L = local('Cadabra');
    return <Frame k="Cadabra" t={t} moves={{ 0: enter(t, 0.2, 0.5), 2: enter(t, 0.1, 0.6, 16) }}
        vars={{ ...hookIn(t, 'tag', 0.45, 0.5), ...tagVars(L.W(5, 'cadabra') - 0.05, null, null, null, null, t) }} />;
}
/** The red line lands right after "cadaver", a beat too eagerly (the wink). */
export function Cadaver() {
    const t = useTime(); const L = local('Cadaver');
    return <Frame k="Cadaver" t={t} push={0.025}
        vars={{ ...tagVars(-1, L.WE(6, 'cadaver') + 0.05, null, null, null, t), ...hookIn(t, 'phone', L.W(6, 'phone') - 0.3, 0.5), ...hookIn(t, 'heard', L.W(6, 'cadaver') - 0.05, 0.45, 8) }} />;
}
export function Relentless() {
    const t = useTime(); const L = local('Relentless');
    const [d0, d1] = dictWindow().map((x) => x - sceneOf('Relentless').from);
    const ins = t >= d0 && t < d1 + 0.3;
    return (
        <AbsoluteFill>
            <Frame k="Relentless" t={t} vars={{ ...tagVars(-1, -1, L.W(7, 'relentless') - 0.05, null, null, t), ...hookIn(t, 'reg', L.W(7, 'registered') - 0.1, 0.55, 0) }}
                moves={{ 1: enter(t, L.W(7, 'registered') - 0.1, 0.55, 0, 40) }} />
            {ins && <Dictionary t={t - d0} dur={d1 - d0} />}
        </AbsoluteFill>
    );
}
/** The 2-3 s insert: push in on the entry; the highlight wipes (with the highlighter's squeak). */
function Dictionary({ t, dur }: { t: number; dur: number }) {
    const o = smooth(prog(t, 0, 0.25)) * leave(t, dur, 0.3);
    const hl = ease(t, 0.55, 0.5);
    return (
        <AbsoluteFill style={{ opacity: o }}>
            <Stage t={t} dur={dur + 0.3} room="paper" push={0.05} origin="66% 42%" vars={{ '--o-book': 1, '--o-hl': smooth(hl * 1.4), '--y-hl': '0px' }}>
                {F.Dictionary.map((L, i) => <AbsoluteFill key={i}>{L()}</AbsoluteFill>)}
            </Stage>
        </AbsoluteFill>
    );
}
export function Chose() {
    const t = useTime(); const L = local('Chose');
    return <Frame k="Chose" t={t} vars={{ ...tagVars(-1, -1, -1, L.W(8, 'chose') - 0.05, L.W(8, 'amazon') - 0.1, t), ...hookIn(t, 'amz', L.W(8, 'amazon') + 0.1, 0.55) }} />;
}

/** Then and now: the 1994 photo drops in, the 2026 photo follows and develops slowly (the wink). */
function Photos({ k, t, a, b }: { k: FK; t: number; a: number; b: number }) {
    const dev = smooth(prog(t, b + 0.4, b + 3.2));
    // develop: the photo's grey veil (the last element of each photo's picture) thins as the photo develops
    return <Frame k={k} t={t} moves={{ 0: { opacity: ease(t, a, 0.55) }, 1: { opacity: ease(t, b, 0.55) } }} vars={{ ...hookIn(t, 'p1', a, 0.55, 16), ...hookIn(t, 'p2', b, 0.55, 16), '--dev': dev }} />;
}
export function ThenNow() {
    const t = useTime(); const L = local('ThenNow');
    return <Photos k="ThenNow" t={t} a={0.1} b={L.W(9, 'later') - 0.2} />;
}
export function Plane() {
    const t = useTime();
    const k = out(prog(t, 0.2, 2.2));
    // the plane flies the path's last stretch to Amazon's card (no spin)
    const x = -420 * (1 - k), y = 120 * (1 - k);
    return <Frame k="Plane" t={t} moves={{ 1: fx(smooth(prog(t, 0.1, 0.4)), x, y) }}
        vars={{ ...draw(t, 'flight', 0.1, 1.6), ...hookIn(t, 'amz', 0.4, 0.5), ...hookIn(t, 'cap', 0.15, 0.5) }} />;
}
export function FaceDown() {
    const t = useTime(); const L = local('FaceDown');
    return <Frame k="FaceDown" t={t} moves={{ 1: enter(t, 0.05, 0.5) }}
        vars={{ ...hookIn(t, 'fd0', L.W(10, 'only') - 0.2, 0.5), ...hookIn(t, 'fd1', L.W(10, 'only') + 0.2, 0.5), ...hookIn(t, 'lens', L.W(10, 'kept') - 0.2, 0.6, 20) }} />;
}

/* ---------------------------------------------------------------- chapter 2 */
export function Flip() {
    const t = useTime(); const L = local('Flip');
    const land = L.W(11, 'land');
    return <Frame k="Flip" t={t} vars={{ ...hookIn(t, 'a', L.W(11, 'awake') - 0.2, 0.45), ...hookIn(t, 'b', L.W(11, 'browse') - 0.2, 0.45),
        ...draw(t, 't5', land - 0.4, 0.7), ...draw(t, 't6', land - 0.25, 0.7), ...hookIn(t, 't5end', land + 0.3, 0.3, 0), ...hookIn(t, 't6end', land + 0.45, 0.3, 0),
        ...hookIn(t, 'amz', land - 0.6, 0.5) }} />;
}
/** The tag drops on its string, spins once, then settles (the wink). The tag's rotation pivots at its hole. */
export function SwingTag() {
    const t = useTime(); const L = local('SwingTag');
    const a = L.W(12, 'tag') - 0.2;
    const spin = out(prog(t, a + 0.35, a + 1.25)) * 360;
    const settle = Math.sin((t - a - 1.25) * 7) * 9 * Math.exp(-(t - a - 1.25) * 2.2) * (t > a + 1.25 ? 1 : 0);
    return <Frame k="SwingTag" t={t} moves={{ 0: enter(t, 0.05, 0.5), 2: { ...fx(smooth(prog(t, a + 0.25, a + 0.5)), 0, 0, 1, spin + settle), transformOrigin: '1056px 588px' }, 3: { opacity: smooth(prog(t, a + 0.25, a + 0.6)) } }}
        vars={{ ...draw(t, 'string', a, 0.45) }} />;
}
/** The receipt prints line by line; the "Referred by" line highlights; then it keeps printing a little too long. */
export function Receipt() {
    const t = useTime(); const L = local('Receipt');
    const a = 0.2;
    const v: Vars = { ...hookIn(t, 'receipt', a, 0.4), ...hookIn(t, 'cap', L.W(13, 'commission') - 0.1, 0.45) };
    ['r0', 'r1', 'r2', 'r3'].forEach((h, i) => Object.assign(v, hookIn(t, h, a + 0.3 + i * 0.35, 0.3, 6)));
    Object.assign(v, hookIn(t, 'extra', L.W(13, 'buy') + 0.1, 0.25, 0));
    ['r90', 'r91', 'r92'].forEach((h, i) => Object.assign(v, hookIn(t, h, L.W(13, 'buy') + 0.1 + i * 0.3, 0.25, 6)));
    return <Frame k="Receipt" t={t} vars={v} />;
}
export function Collecting() {
    const t = useTime();
    return <Frame k="Collecting" t={t} vars={{ ...hookIn(t, 'tag', 0.1, 0.5), ...hookIn(t, 'payee', 0.3, 0.5), ...hookIn(t, 'cap', 0.6, 0.45) }} />;
}
export function Holder() {
    const t = useTime(); const L = local('Holder');
    const amz = L.W(14, 'amazon') - 0.1;
    const k = smooth(prog(t, amz + 0.15, amz + 0.33));
    return <Frame k="Holder" t={t} moves={{ 2: { transform: `scale(${(1.18 - 0.18 * k).toFixed(4)})`, transformOrigin: '1490px 490px' } }} vars={{ ...hookIn(t, 'rec', 0.1, 0.55), ...draw(t, 'th', amz, 0.4), ...hookIn(t, 'thend', amz + 0.35, 0.2, 0), ...hookIn(t, 'stamp', amz + 0.15, 0.45) }} />;
}
export function OwnDoor() {
    const t = useTime(); const L = local('OwnDoor');
    const sw = Math.sin(t * 2.2) * 2.5;
    return <Frame k="OwnDoor" t={t} moves={{ 2: { ...fx(1, 0, 0, 1, sw), transformOrigin: '1112px 720px' } }}
        vars={{ ...hookIn(t, 'amz', 0.05, 0.5), ...hookIn(t, 'tag', 0.35, 0.5), ...hookIn(t, 'cap', L.W(14, 'why') - 0.1, 0.45) }} />;
}
export function Bookmall() {
    const t = useTime(); const L = local('Bookmall');
    const nowhere = L.W(15, 'nowhere') - 0.3;
    return <Frame k="Bookmall" t={t} moves={{ 0: enter(t, 0.05, 0.5), 3: { ...fx(smooth(prog(t, L.W(15, 'error') + 0.5, L.W(15, 'error') + 0.9)), 0, (1 - out(prog(t, L.W(15, 'error') + 0.5, L.W(15, 'error') + 1.0))) * 40), transformOrigin: '1680px 760px' } }}
        vars={{ ...draw(t, 't9', nowhere, 0.6), ...hookIn(t, 't9end', nowhere + 0.55, 0.25, 0), ...hookIn(t, 'err', L.W(15, 'error') - 0.2, 0.45), '--o-cactus': 1 }} />;
}
export function PickUp() {
    const t = useTime(); const L = local('PickUp');
    const up = out(prog(t, L.W(16, 'pick') - 0.2, L.W(16, 'pick') + 0.6));
    return <Frame k="PickUp" t={t} moves={{ 0: fx(1, 0, -24 * up) }}
        vars={{ ...hookIn(t, 'tag', 0.1, 0.5), ...write(t, 'n0', 0.3, 0.6), ...hookIn(t, 'cap', L.WE(16, 'disappear') + 0.1, 0.45) }} />;
}

/* ---------------------------------------------------------------- chapter 3 */
/** Each typo appears, its thread draws to the same card; the first thread misses, then tries again and lands (the wink). */
export function Typos() {
    const t = useTime(); const L = local('Typos');
    const c = [L.W(18, 'missing') - 0.2, L.W(18, 'missing', 1) - 0.2, L.W(18, 'swapped') - 0.4];
    const miss = draw(t, 'miss', c[0] + 0.15, 0.45);
    const missO = (1 - smooth(prog(t, c[0] + 0.65, c[0] + 0.95)));
    const v: Vars = { ...hookIn(t, 'amz', 0.1, 0.5), ...miss, '--o-miss': missO,
        ...hookIn(t, 'c0', c[0], 0.45), ...draw(t, 'ty0', c[0] + 0.85, 0.5), ...hookIn(t, 'c1', c[1], 0.45), ...draw(t, 'ty1', c[1] + 0.25, 0.5),
        ...hookIn(t, 'c2', c[2], 0.45), ...draw(t, 'ty2', c[2] + 0.25, 0.5) };
    return <Frame k="Typos" t={t} moves={{ 0: { opacity: missO } }} vars={v} />;
}
/** amazon.com with its o; on "the O left out" the o lifts out of the word and turns into the frame's orange o. */
export function MissingO() {
    const t = useTime(); const L = local('MissingO');
    const o = L.W(19, 'o') - 0.15;
    const k = out(prog(t, o, o + 0.7));
    return <Frame k="MissingO" t={t} push={0.04} moves={{ 0: enter(t, 0.05, 0.5) }} vars={{ '--o-o': 1, '--y-o': `${(208 * (1 - k)).toFixed(1)}px` }} />;
}
/** The stamp sheet; the .cm stamp is postmarked exactly on "Cameroon" (the wink). */
export function Stamps() {
    const t = useTime(); const L = local('Stamps');
    const v: Vars = {};
    ['s0', 's1', 's2', 's3'].forEach((h, i) => Object.assign(v, hookIn(t, h, 0.1 + i * 0.12, 0.45)));
    const pm = L.W(19, 'cameroon');
    Object.assign(v, { '--o-postmark': smooth(prog(t, pm, pm + 0.08)), '--y-postmark': '0px' }, hookIn(t, 'cap', L.W(19, 'country') - 0.1, 0.4));
    return <Frame k="Stamps" t={t} moves={{ 0: enter(t, 0.0, 0.5) }} vars={v} />;
}
export function MapScene() {
    const t = useTime();
    return <Frame k="Map" t={t} push={0.05} origin="35% 62%" moves={{ 0: enter(t, 0.3, 0.5), 2: enter(t, 1.0, 0.4), 3: enter(t, 0.9, 0.4), 4: enter(t, 1.0, 0.4), 5: enter(t, 0.9, 0.4), 6: enter(t, 1.0, 0.4) }}
        vars={draw(t, 'cm', 0.1, 1.0)} />;
}
export function Clipping() {
    const t = useTime(); const L = local('Clipping');
    return <Frame k="Clipping" t={t} vars={{ ...hookIn(t, 'clip', 0.1, 0.6, 20), ...hookIn(t, 'warn', L.W(20, 'bombarded') - 0.1, 0.45) }} />;
}
/** The chart builds while she sets it up: Google and Microsoft on "study", Amazon's bar (the orange one) on "Amazon". */
export function Targeted() {
    const t = useTime(); const L = local('Targeted');
    const g = [L.W(21, 'study') - 0.1, L.W(21, 'study') + 0.5, L.W(21, 'amazon') - 0.1];
    const grow = (i: number): CSSProperties => ({ transform: `scaleX(${out(prog(t, g[i], g[i] + 0.6)).toFixed(4)})`, transformOrigin: '480px 0px', willChange: 'transform' });
    return <Frame k="Targeted" t={t} moves={{ 0: enter(t, 0.05, 0.4), 2: enter(t, g[0] - 0.2, 0.4), 3: grow(0), 4: enter(t, g[0] + 0.45, 0.3), 5: enter(t, g[1] - 0.15, 0.4), 6: grow(1), 7: enter(t, g[1] + 0.45, 0.3),
        8: enter(t, g[2] - 0.15, 0.4), 9: grow(2), 10: enter(t, g[2] + 0.45, 0.3), 11: enter(t, g[0] + 0.6, 0.4, 0) }}
        vars={{ ...hookIn(t, 'cap', 0.15, 0.45), '--o-b0': 1, '--o-b1': 1, '--o-b2': 1 }} />;
}
export function Locks() {
    const t = useTime(); const L = local('Locks');
    const v: Vars = {};
    ['k0', 'k1', 'k2', 'k3'].forEach((h, i) => Object.assign(v, hookIn(t, h, 0.1 + i * 0.18, 0.45)));
    const lock = L.W(22, 'locks') - 0.15;
    Object.assign(v, hookIn(t, 'lock', lock, 0.4, 30), hookIn(t, 'cap', lock + 0.3, 0.45));
    return <Frame k="Locks" t={t} moves={{ 5: { opacity: ease(t, lock, 0.4) } }} vars={v} />;
}

/* ---------------------------------------------------------------- your names */
export function Boxes() {
    const t = useTime(); const L = local('Boxes');
    const cues = [L.W(23, 'old') - 0.2, L.W(23, 'retired') - 0.25, L.W(23, 'product') + 0.1, L.W(23, 'your') - 0.1];
    const v: Vars = { ...hookIn(t, 'cap', 0.1, 0.45) };
    cues.forEach((c, i) => Object.assign(v, hookIn(t, `b${i}`, c, 0.45, 20)));
    Object.assign(v, hookIn(t, 'web', cues[1] + 0.9, 0.6, 0));
    const lbl: Record<number, CSSProperties> = { 3: enter(t, cues[0] + 0.2, 0.4), 6: enter(t, cues[1] + 0.2, 0.4), 9: enter(t, cues[2] + 0.2, 0.4), 12: enter(t, cues[3] + 0.2, 0.4) };
    [1, 4, 7, 10].forEach((i, j) => { lbl[i] = { opacity: ease(t, cues[j], 0.45) }; });
    return <Frame k="Boxes" t={t} moves={lbl} vars={v} />;
}
/** The trip: the cab drives the route; at the junction the route bends somewhere else; "Recalculating…". */
export function Taxi() {
    const t = useTime(); const L = local('Taxi');
    const go = out(prog(t, 0.3, 3.2));
    const bend = L.W(24, 'where') - 0.2;
    return <Frame k="Taxi" t={t} moves={{ 4: fx(1, -380 * (1 - go), 0) }}
        vars={{ ...draw(t, 'route', 0.1, 1.2), ...hookIn(t, 'home', 0.3, 0.4, 0), ...draw(t, 'wrong', bend, 0.8), ...hookIn(t, 'recalc', bend + 0.6, 0.35, 8), ...hookIn(t, 'cap', 0.15, 0.45), '--o-cab': 1 }} />;
}
export function Home301() {
    const t = useTime(); const L = local('Home301');
    const v: Vars = {};
    [0, 1, 2, 3].forEach((i) => Object.assign(v, hookIn(t, `h${i}`, 0.1 + i * 0.15, 0.4), draw(t, `th${i}`, L.W(25, 'home') - 0.2 + i * 0.12, 0.6)));
    Object.assign(v, hookIn(t, 'chip', L.W(25, 'three-oh-one') - 0.15, 0.4), hookIn(t, 'lock', L.W(25, 'permanent') - 0.1, 0.45, 20));
    return <Frame k="Home301" t={t} moves={{ 8: enter(t, L.W(25, 'home') - 0.3, 0.5) }} vars={v} />;
}
export function Checker() {
    const t = useTime(); const L = local('Checker');
    return <Frame k="Checker" t={t} vars={{ ...hookIn(t, 'card', 0.1, 0.55, 16), ...hookIn(t, 'lens', L.W(26, 'check') - 0.1, 0.5, 16), ...hookIn(t, 'cap', L.W(26, 'check') + 0.1, 0.45) }} />;
}
export function Dashboard() {
    const t = useTime(); const L = local('Dashboard');
    return <Frame k="Dashboard" t={t} moves={{ 1: enter(t, 0.8, 0.4) }} vars={{ ...hookIn(t, 'card', 0.1, 0.55, 16), ...hookIn(t, 'cap', L.W(27, 'shows') - 0.2, 0.45) }} />;
}

/* ---------------------------------------------------------------- epilogue + sign-off */
/** The extra e types; nothing comes back; one beat of silence; the red X presses itself, late (the wink). */
export function ExtraE() {
    const t = useTime(); const L = local('ExtraE');
    const nothing = L.W(29, 'nothing');
    const press = L.WE(29, 'nothing') + 0.7;
    const down = smooth(prog(t, press, press + 0.08)) * (1 - smooth(prog(t, press + 0.12, press + 0.3)));
    return <Frame k="ExtraE" t={t} moves={{ 1: { ...fx(smooth(prog(t, nothing + 0.1, nothing + 0.45)), 0, 10 * down, 1 - 0.03 * down), transformOrigin: '1450px 670px' } }}
        vars={{ ...hookIn(t, 'bar', 0.05, 0.5), ...hookIn(t, 'caret', 0, 0.2), ...hookIn(t, 'cap', nothing - 0.05, 0.4), '--o-x': 1 }} />;
}
/** "Amazon guards the typos of the name it chose": the locked typo cards come back (the Locks frame, already built). */
export function Guards() {
    const t = useTime();
    const v: Vars = {};
    ['k0', 'k1', 'k2', 'k3'].forEach((h, i) => Object.assign(v, hookIn(t, h, 0.1 + i * 0.12, 0.4)));
    Object.assign(v, hookIn(t, 'lock', 0.7, 0.4, 30), { '--o-cap': 0 });
    return <Frame k="Locks" scene="Guards" t={t} moves={{ 5: { opacity: ease(t, 0.7, 0.4) } }} vars={v} />;
}
export function Callback() {
    const t = useTime(); const L = local('Callback');
    return <Frame k="Callback" t={t} vars={{ ...hookIn(t, 'p1', 0.1, 0.55, 16), ...hookIn(t, 'p2', 0.45, 0.55, 16), ...hookIn(t, 'cap', L.W(30, 'relentless') - 0.1, 0.5) }} />;
}
export function SignOff() {
    const t = useTime();
    return <Frame k="SignOff" t={t} push={0.015} moves={{ 0: enter(t, 0.05, 0.5), 2: enter(t, 1.2, 0.5), 4: enter(t, 2.0, 0.5), 5: enter(t, 2.2, 0.5) }}
        vars={{ ...hookIn(t, 'sotitle', 0.25, 0.6), ...draw(t, 'st', 0.6, 0.8), ...hookIn(t, 'stend', 1.3, 0.3, 0) }} />;
}

export const SCENE_COMPONENTS: Record<string, () => ReactElement> = {
    Hook, Glitch, Since, SeriesTitle, Ch1, Cadabra, Cadaver, Relentless, Chose, ThenNow, Plane, FaceDown, Ch2, Flip, SwingTag, Receipt, Collecting,
    Holder, OwnDoor, Bookmall, PickUp, Ch3, Typos, MissingO, Stamps, Map: MapScene, Clipping, Targeted, Locks, Boxes, Taxi, Home301, Checker, Dashboard,
    Epilogue, ExtraE, Guards, Callback, SignOff,
};

