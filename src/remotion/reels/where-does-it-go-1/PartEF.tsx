/* Parts E and F · your names, and the reward (beats 19-23).
   E: "You're not Amazon." Your own names arrive on her words (an old brand, a retired product, a typo of your name;
   demo names, all unregistered, checked Dec 10); people still type them; their threads run out to nowhere: a question,
   an error page, a question. F: RedirHub, for the first time: the Redirect Checker runs the trace from the start of the
   film (relentless.com: 301, 302, 200, as traced); then your names are pointed home, padlock on; the end card, with room
   on the right for YouTube's end-screen elements. */
import { Img, staticFile } from 'remotion';
import { prog, useTime } from '../../lib/anim';
import { curve, DomainPill, kicker, Padlock, pillW, pop, Pulses, rise, Thread, typed } from './bits';
import { at, voEnd, word } from './timeline';
import { C, ease, inOut, lerp, smooth, type P } from './world';

const T = {
    s19: at(19),
    old: word(19, 'old'),
    product: word(19, 'product'),
    typos: word(19, 'typos'),
    someone: word(20, 'someone'),
    where: word(20, 'where'),
    s21: at(21),
    redir: word(21, 'redir'),
    every: word(21, 'every'),
    run: word(21, 'run'),
    free: word(21, 'free'),
    checker: word(21, 'checker'),
    nowhere: word(22, 'nowhere'),
    points: word(22, 'points'),
    padlock: word(22, 'padlock'),
    end22: voEnd(22),
    which: word(23, 'which'),
    comments: word(23, 'comments'),
};
const YOURS: { d: string; cap: string; y: number; a: number; to: 'q' | 'err' }[] = [
    { d: 'myoldbrand.com', cap: 'an old brand', y: 2470, a: 0, to: 'q' },
    { d: 'myretiredproduct.com', cap: 'a product you retired', y: 2650, a: 1, to: 'err' },
    { d: 'mybarnd.com', cap: 'a typo of your name', y: 2830, a: 2, to: 'q' },
];
const X0 = 1500;
const Q_X = 2640; // where their threads run out
const SITE: P = [2720, 2650];
const CHK = { x: 2820, y: 2380, w: 1240 };

export function PartEF() {
    const t = useTime();
    if (t < T.s19 - 1) return null;
    const head = rise(t, T.s19 - 0.1, 0.45, 20);
    const nowhere = smooth(prog(t, T.nowhere - 0.2, T.nowhere + 0.3));
    const home = ease(t, T.points - 0.15, 0.9, inOut);
    const logo = rise(t, T.redir - 0.2, 0.5, 16);
    // the dead ends step aside while the camera is on the checker (they peeked in at its edge), and come back for "nowhere"
    const endsO = 1 - ease(t, word(21, "we're") - 0.5, 0.4) + ease(t, at(22) - 0.2, 0.4);
    return (
        <>
            {/* E: your names */}
            <div style={{ position: 'absolute', left: X0, top: 2190, fontSize: 80, fontWeight: 800, letterSpacing: '-0.035em', whiteSpace: 'nowrap', ...head }}>
                You're not Amazon. <span style={{ color: C.lblue, opacity: ease(t, word(19, 'but') - 0.1, 0.4) }}>But…</span>
            </div>
            {YOURS.map((y, i) => {
                const a = [T.old, T.product, T.typos][i] - 0.15;
                const w = pillW(y.d, 32);
                const from: P = [X0 + w + 4, y.y];
                const qEnd: P = [Q_X, y.y];
                const out = curve(from, qEnd, 0);
                const outDraw = ease(t, T.where - 0.3 + i * 0.12, 0.6) * (1 - home);
                const homePts = curve(from, [SITE[0] - 6, SITE[1] + (i - 1) * 26], 30);
                return (
                    <div key={y.d}>
                        <DomainPill x={X0} y={y.y} text={y.d} size={32} style={pop(t, a, 0.4)} />
                        <div style={{ position: 'absolute', left: X0 + 8, top: y.y + 40, fontSize: 20, fontWeight: 600, color: C.soft, ...rise(t, a + 0.15, 0.4, 8) }}>{y.cap}</div>
                        {/* people still type it */}
                        {(() => {
                            const s0 = T.someone - 0.25 + i * 0.3;
                            const box = rise(t, s0, 0.25, 8);
                            const gone = 1 - smooth(prog(t, s0 + 0.75, s0 + 0.95));
                            const fly = ease(t, s0 + 0.8, 0.45, inOut);
                            return (
                                <>
                                    {gone > 0 && Number(box.opacity) > 0 && (
                                        <div style={{ position: 'absolute', left: 1075, top: y.y - 26, width: 380, height: 52, borderRadius: 26, background: '#FFFFFF', color: C.ink, display: 'flex', alignItems: 'center',
                                            paddingLeft: 20, boxSizing: 'border-box', fontSize: 22, fontWeight: 500, boxShadow: '0 12px 26px rgba(0,0,0,0.35)', ...box, opacity: Number(box.opacity) * gone }}>
                                            {typed(t, y.d, s0 + 0.1, s0 + 0.6, i + 4)}<span style={{ width: 2.5, height: 24, marginLeft: 2, background: C.blue }} />
                                        </div>
                                    )}
                                    {fly > 0 && fly < 1 && <div style={{ position: 'absolute', left: lerp(1455, X0 - 6, fly) - 8, top: y.y - 8, width: 16, height: 16, borderRadius: 8, background: '#FFFFFF', boxShadow: '0 0 12px rgba(124,183,232,0.9)' }} />}
                                </>
                            );
                        })()}
                        {/* …where do they go? nowhere */}
                        <Thread pts={out} draw={outDraw} color={y.to === 'err' ? '#5B6676' : C.blue} width={5} opacity={endsO} />
                        {outDraw > 0.95 && endsO > 0 && (y.to === 'q' ? (
                            <div style={{ position: 'absolute', left: qEnd[0] + 10, top: y.y - 44, fontSize: 70, fontWeight: 800, color: nowhere > 0 ? C.red : C.lblue, opacity: (1 - home) * endsO }}>?</div>
                        ) : (
                            <div style={{ position: 'absolute', left: qEnd[0] + 10, top: y.y - 40, width: 270, height: 80, borderRadius: 14, background: '#E9EDF2', color: C.ink, padding: '12px 18px', boxSizing: 'border-box', opacity: (1 - home) * endsO }}>
                                <div style={{ fontSize: 24, fontWeight: 800, color: C.red }}>✕ Can't be reached</div><div style={{ fontSize: 17, color: C.ink2 }}>This site can't be reached</div>
                            </div>
                        ))}
                        {/* F: pointed home */}
                        <Thread pts={homePts} draw={home} color={C.teal} width={6} end="home" />
                        <Pulses pts={homePts} t={t} from={T.points + 0.7 + i * 0.15} to={T.end22 + 0.4} every={0.9} color="#DFF7F2" />
                    </div>
                );
            })}
            {/* your site, padlock on */}
            <div style={{ position: 'absolute', left: SITE[0], top: SITE[1] - 60, width: 300, height: 120, borderRadius: 20, background: '#FFFFFF', color: C.ink, boxShadow: '0 24px 60px rgba(0,0,0,0.4)',
                display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 16, fontSize: 32, fontWeight: 700, ...pop(t, T.points - 0.3, 0.45) }}>
                your site
            </div>
            <Padlock x={SITE[0] + 270} y={SITE[1] - 64} s={1.5} style={pop(t, T.padlock - 0.1, 0.4)} />

            {/* F: RedirHub, and the Redirect Checker running the first trace */}
            <Img src={staticFile('audio/where-does-it-go-1/img/redirhub-logo-white.svg')} style={{ position: 'absolute', left: CHK.x, top: CHK.y - 130, height: 56, ...logo }} />
            <Checker t={t} />

            {/* the end card */}
            <EndCard t={t} />
        </>
    );
}

function Checker({ t }: { t: number }) {
    const card = rise(t, T.redir + 0.2, 0.5, 24, at(22) - 0.2, 0.5); // it makes way for your names, pointed home
    if (Number(card.opacity) <= 0) return null;
    const text = typed(t, 'relentless.com', T.every - 0.1, T.every + 0.55, 3);
    const press = t >= T.every + 0.65 && t < T.every + 0.85;
    const hops: [string, string][] = [['http://relentless.com', '301'], ['https://relentless.com', '302'], ['https://www.amazon.com', '200']];
    const free = pop(t, T.free - 0.1, 0.4);
    const also = rise(t, T.run - 0.1, 0.45, 12);
    return (
        <div style={{ position: 'absolute', left: CHK.x, top: CHK.y, width: CHK.w, ...card }}>
            <div style={{ borderRadius: 22, background: '#FFFFFF', overflow: 'hidden', boxShadow: '0 30px 80px rgba(0,0,0,0.45)', color: C.ink }}>
                <div style={{ padding: '28px 30px 22px', display: 'flex', flexDirection: 'column', gap: 18 }}>
                    <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
                        <span style={{ fontSize: 28, fontWeight: 600 }}>Redirect Checker</span>
                        <span style={{ padding: '4px 12px', borderRadius: 999, background: '#E6F6F3', color: '#127A6C', fontSize: 18, fontWeight: 700, ...free }}>Free</span>
                    </div>
                    <div style={{ display: 'flex', gap: 14 }}>
                        <div style={{ flex: 1, height: 64, borderRadius: 12, boxShadow: 'inset 0 0 0 1px #D0D5DD', display: 'flex', alignItems: 'center', padding: '0 20px', fontSize: 26 }}>
                            {text}{t < T.every + 0.7 && <span style={{ width: 2.5, height: 28, marginLeft: 2, background: C.blue }} />}
                        </div>
                        <span style={{ display: 'inline-flex', alignItems: 'center', padding: '0 28px', borderRadius: 12, background: C.blue, color: '#FFFFFF', fontSize: 24, fontWeight: 600, transform: press ? 'scale(0.94)' : undefined }}>Check</span>
                    </div>
                </div>
                {hops.map(([u, c], k) => {
                    const r = rise(t, T.every + 0.95 + k * 0.32, 0.35, 10);
                    return (
                        <div key={u} style={{ display: 'flex', alignItems: 'center', gap: 18, padding: '18px 26px', borderTop: '1px solid #EAECF0', ...r }}>
                            <span style={{ width: 36, height: 36, borderRadius: '50%', background: '#F2F4F7', color: '#344054', fontSize: 18, fontWeight: 700, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{k + 1}</span>
                            <span style={{ fontSize: 26, flex: 1 }}>{u}</span>
                            <span style={{ fontSize: 20, fontWeight: 700, padding: '6px 12px', borderRadius: 8, background: c === '200' ? '#ECFDF3' : '#E8F0F8', color: c === '200' ? '#067647' : '#1962A4' }}>{c}</span>
                        </div>
                    );
                })}
            </div>
            <div style={{ marginTop: 26, display: 'flex', alignItems: 'center', gap: 14, flexWrap: 'wrap', ...also }}>
                <span style={{ ...kicker, fontSize: 16 }}>ALSO TRACED IN THIS VIDEO</span>
                {['amzon.com', 'amazon.cm', 'relentles.com'].map((d) => <span key={d} style={{ padding: '8px 16px', borderRadius: 999, border: `2px solid ${C.blue}`, fontSize: 20, fontWeight: 500 }}>{d}</span>)}
            </div>
        </div>
    );
}

function EndCard({ t }: { t: number }) {
    const a = T.end22 + 0.4;
    if (t < a - 0.5) return null;
    const ttl = (i: number) => ease(t, a + 0.3 + i * 0.03, 0.5);
    const thread = ease(t, a, 1.2, inOut);
    const pts: [P, P, P, P] = [[SITE[0] + 150, SITE[1] + 62], [SITE[0] + 150, 3200], [1366, 3160], [1366, 3426]];
    return (
        <>
            <Thread pts={pts} draw={thread} end="arrive" />
            <div style={{ position: 'absolute', left: 1400, top: 3420 }}>
                <div style={{ ...kicker, fontSize: 22, opacity: ttl(0) }}>EPISODE #1 · RELENTLESS.COM</div>
                <div style={{ marginTop: 16, fontSize: 120, fontWeight: 800, letterSpacing: '-0.045em', lineHeight: 1, whiteSpace: 'nowrap' }}>
                    {'Where Does It Go?'.split('').map((ch, i) => <span key={i} style={{ display: 'inline-block', whiteSpace: 'pre', opacity: ttl(i + 1), transform: `translateY(${(1 - ttl(i + 1)) * 30}px)` }}>{ch}</span>)}
                </div>
                <div style={{ marginTop: 34, fontSize: 40, fontWeight: 700, ...rise(t, T.which - 0.1, 0.45, 14) }}>Which domain should we follow next?</div>
                <div style={{ marginTop: 10, fontSize: 32, fontWeight: 600, color: C.lblue, ...rise(t, T.comments - 0.4, 0.45, 14) }}>↓ Tell us in the comments</div>
                <Img src={staticFile('audio/where-does-it-go-1/img/redirhub-logo-white.svg')} style={{ marginTop: 56, height: 44, display: 'block', ...rise(t, T.comments + 0.2, 0.5, 10) }} />
            </div>
        </>
    );
}
