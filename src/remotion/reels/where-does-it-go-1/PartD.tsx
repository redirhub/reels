/* Part D · the twist (beats 15-18). On "the name it almost had", a second browser window opens below Amazon's; the
   camera dives into it. "relentles.com" types in, one S short (the missing s, in orange, drops away); Enter; the address
   hops to a domain marketplace's listing and a for-sale page paints: not Amazon. The record: registered Nov 7, 2025.
   The camera pulls back to three rows: relentless.com → Amazon (kept), relentles.com → for sale, and three more typos of
   relentless → parked pages. None leads to Amazon. "Still the address. Not every spelling."
   Facts: RDAP + traces, Dec 10 (fact-check-claude.md). The for-sale page is drawn generically (no marketplace's look). */
import { prog, useTime } from '../../lib/anim';
import { curve, DomainPill, kicker, pillW, pop, Pulses, rise, Thread, typed } from './bits';
import { BAR, BH, BW, Lock, TOP } from './Opening';
import { aThread } from './PartB';
import { at, voEnd, word, wordEnd } from './timeline';
import { A_END, back, C, CHECKED, ease, smooth } from './world';

const T = {
    almost: word(15, 'almost'),
    s16: at(16),
    typeA: word(16, 'relentless') - 0.1,
    typeB: wordEnd(16, 'relentless') + 0.15,
    s: word(16, 's'),
    end16: voEnd(16),
    not: word(17, 'not'),
    forsale: word(17, 'forsale'),
    somebody: word(17, 'somebody'),
    registered: word(17, 'registered'),
    market: word(17, 'market'),
    other: word(17, 'other'),
    typos: word(17, 'typos'),
    parked: word(17, 'parked'),
    notOne: word(17, 'not', 1),
    s18: at(18),
    still: word(18, 'still'),
    spelling: word(18, 'spelling'),
};
const ENTER = T.end16 + 0.45;
const HOP = ENTER + 0.45;
const PAINT = T.not - 0.3;
const URL2 = 'relentles.com';
/** The second window: same size as part A's, directly below Amazon's. */
export const B2 = { cx: A_END.browser.cx, cy: 1420, s: A_END.browser.s };
const edge2 = () => ({ left: B2.cx - (BW / 2) * B2.s, right: B2.cx + (BW / 2) * B2.s, top: B2.cy - (BH / 2) * B2.s, bottom: B2.cy + (BH / 2) * B2.s });
const ROW3: [string, number][] = [['relentlss.com', 1720], ['relentlesss.com', 1840], ['relentess.com', 1960]];

/** Where relentless loses its second s: a small orange gap with a caret under it and the s floating above. */
function MissingS({ k }: { k: number }) {
    const open = smooth(Math.min(1, k * 2.5));
    return (
        <span style={{ display: 'inline-block', position: 'relative', width: `${0.55 * open}em`, height: '1em' }}>
            <span style={{ position: 'absolute', left: '50%', bottom: -14, transform: 'translateX(-50%)', color: C.orange, fontSize: '0.8em', fontWeight: 800, opacity: open }}>^</span>
            <span style={{ position: 'absolute', left: '50%', top: '-1.2em', transform: `translateX(-50%) translateY(${(1 - open) * 10}px)`, color: C.orange, fontWeight: 800, opacity: open }}>s</span>
        </span>
    );
}

function Window({ t }: { t: number }) {
    const typedText = typed(t, URL2, T.typeA, T.typeB, 11);
    const loading = t >= ENTER && t < PAINT;
    const paint = ease(t, PAINT, 0.35);
    const addr = t < ENTER ? '' : t < HOP ? URL2 : 'https://www.hugedomains.com/domain_profile.cfm?d=relentles.com';
    const addrK = ease(t, t < HOP ? ENTER : HOP, 0.22);
    const bar = t < ENTER ? 0 : Math.min(1, prog(t, ENTER, PAINT));
    const key = ease(t, ENTER - 0.5, 0.3) * (1 - ease(t, ENTER + 0.35, 0.25));
    const press = t >= ENTER - 0.06 ? 1 : 0;
    const sGone = prog(t, T.s - 0.15, T.s + 0.5);
    const notAmazon = pop(t, T.not, 0.4);
    const rec = rise(t, T.registered - 0.1, 0.45, 14);
    const market = pop(t, T.market - 0.2, 0.4);
    return (
        <div style={{ position: 'absolute', left: 0, top: 0, width: BW, height: BH, borderRadius: 18, overflow: 'hidden', background: '#FFFFFF', boxShadow: '0 40px 100px rgba(0,0,0,0.5)', color: C.ink }}>
            {/* chrome: one tab */}
            <div style={{ position: 'absolute', left: 0, top: 0, width: BW, height: TOP, background: C.chrome }}>
                {[0, 1, 2].map((i) => <div key={i} style={{ position: 'absolute', left: 22 + i * 22, top: 20, width: 12, height: 12, borderRadius: 6, background: '#C9CED6' }} />)}
                <div style={{ position: 'absolute', left: 100, top: 12, width: 260, height: 40, borderRadius: '10px 10px 0 0', background: '#FFFFFF' }}>
                    <div style={{ position: 'absolute', left: 16, top: 12, width: 16, height: 16, borderRadius: 8, border: `2px solid ${loading ? C.blue : '#B4BCC8'}`, borderTopColor: loading ? 'transparent' : undefined,
                        transform: `rotate(${(t * 720) % 360}deg)`, boxSizing: 'border-box' }} />
                    <div style={{ position: 'absolute', left: 42, top: 10, fontSize: 16, whiteSpace: 'nowrap' }}>{t < ENTER ? 'New Tab' : URL2}</div>
                </div>
            </div>
            <div style={{ position: 'absolute', left: 0, top: TOP, width: BW, height: BAR, background: '#FFFFFF', borderBottom: `1px solid ${C.line}` }}>
                <div style={{ position: 'absolute', left: 140, top: 9, width: 1300, height: 38, borderRadius: 19, background: '#F1F3F6', overflow: 'hidden' }}>
                    {addr ? (
                        <div style={{ position: 'absolute', left: 22, top: 8, fontSize: 18, fontWeight: 500, display: 'flex', gap: 10, alignItems: 'center', opacity: addrK, transform: `translateY(${(1 - addrK) * 10}px)` }}>
                            {t >= HOP && <Lock />}<span>{addr}</span>
                        </div>
                    ) : <div style={{ position: 'absolute', left: 22, top: 8, fontSize: 18, color: '#9AA3AF' }}>Search or type a URL</div>}
                </div>
            </div>
            {/* new tab: the search box, typed one S short */}
            {paint < 1 && t < ENTER + 0.3 && (
                <div style={{ position: 'absolute', left: 440, top: TOP + BAR + 300, width: 720, height: 64, borderRadius: 32, background: '#FFFFFF', boxShadow: '0 14px 34px rgba(16,24,40,0.18), 0 0 0 1px rgba(16,24,40,0.08)',
                    display: 'flex', alignItems: 'center', paddingLeft: 30, boxSizing: 'border-box', fontSize: 26, opacity: 1 - ease(t, ENTER + 0.05, 0.2) }}>
                    <span style={{ fontWeight: 500, display: 'inline-flex', alignItems: 'baseline' }}>
                        {typedText.slice(0, 9)}
                        {/* the missing s: a gap opens where it should be, marked in orange, held until Enter */}
                        {typedText.length >= 9 && <MissingS k={sGone} />}
                        {typedText.slice(9)}
                    </span>
                    <span style={{ width: 2.5, height: 30, marginLeft: 2, background: C.blue }} />
                </div>
            )}
            {key > 0 && (
                <div style={{ position: 'absolute', left: 1190, top: TOP + BAR + 296, opacity: key, transform: `translateY(${(1 - key) * 16 + press * 5}px)` }}>
                    <div style={{ width: 150, height: 72, borderRadius: 14, background: '#FFFFFF', boxShadow: press ? '0 2px 0 #C3CAD5' : '0 7px 0 #C3CAD5, 0 12px 22px rgba(16,24,40,0.16)',
                        display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 10, fontSize: 24, fontWeight: 600 }}>enter <span style={{ fontSize: 26 }}>⏎</span></div>
                </div>
            )}
            {bar > 0 && bar < 1 && <div style={{ position: 'absolute', left: 0, top: TOP + BAR, height: 4, width: BW * bar, background: C.blue }} />}
            {t >= HOP && t < PAINT + 0.4 && (
                <div style={{ position: 'absolute', left: 150, top: TOP + BAR + 18, opacity: ease(t, HOP, 0.3) * (1 - ease(t, PAINT + 0.1, 0.3)), display: 'flex', alignItems: 'center', gap: 12, height: 44,
                    padding: '0 18px', borderRadius: 22, background: 'rgba(255,255,255,0.96)', boxShadow: '0 8px 22px rgba(16,24,40,0.18)', fontSize: 19 }}>
                    <span style={{ color: C.ink2 }}>→</span><span style={{ fontWeight: 500 }}>www.hugedomains.com</span>
                </div>
            )}
            {/* the page: a domain for sale (drawn generically) */}
            {paint > 0 && (
                <div style={{ position: 'absolute', left: 0, top: TOP + BAR, width: BW, height: BH - TOP - BAR, opacity: paint, background: '#F7F8FA' }}>
                    <div style={{ height: 64, background: '#FFFFFF', borderBottom: `1px solid ${C.line}`, display: 'flex', alignItems: 'center', gap: 16, paddingLeft: 40 }}>
                        <div style={{ width: 34, height: 34, borderRadius: 8, background: '#D5DBE3' }} /><div style={{ width: 180, height: 14, borderRadius: 7, background: '#D5DBE3' }} />
                    </div>
                    <div style={{ position: 'absolute', left: 120, top: 120, fontSize: 30, color: C.ink2, fontWeight: 600 }}>This domain is for sale</div>
                    <div style={{ position: 'absolute', left: 120, top: 168, fontSize: 104, fontWeight: 800, letterSpacing: '-0.04em' }}>relentles.com</div>
                    <div style={{ position: 'absolute', left: 120, top: 330, display: 'flex', gap: 20, alignItems: 'center' }}>
                        <div style={{ width: 180, height: 40, borderRadius: 8, background: '#C9D2DE' }} />
                        <div style={{ padding: '18px 40px', borderRadius: 12, background: '#C9D2DE', color: '#FFFFFF', fontSize: 26, fontWeight: 700 }}>Buy now</div>
                    </div>
                    {/* the record */}
                    <div style={{ position: 'absolute', left: 120, top: 480, padding: '18px 26px', borderRadius: 16, background: C.navy, color: '#FFFFFF', display: 'flex', gap: 40, ...rec }}>
                        <div><div style={{ ...kicker, fontSize: 15 }}>REGISTERED</div><div style={{ marginTop: 6, fontSize: 26, fontWeight: 700 }}>Nov 7, 2025</div></div>
                        <div><div style={{ ...kicker, fontSize: 15 }}>REGISTRAR</div><div style={{ marginTop: 6, fontSize: 26, fontWeight: 700 }}>DropCatch.com</div></div>
                    </div>
                    <div style={{ position: 'absolute', left: 1040, top: 160, padding: '14px 30px', borderRadius: 14, border: `6px solid ${C.red}`, color: C.red, fontSize: 48, fontWeight: 800,
                        letterSpacing: '0.04em', transform: `rotate(-6deg) ${notAmazon.transform}`, opacity: notAmazon.opacity }}>NOT AMAZON</div>
                    <div style={{ position: 'absolute', left: 1040, top: 330, fontSize: 32, fontWeight: 800, color: C.ink, ...market }}>On the market.</div>
                </div>
            )}
        </div>
    );
}

export function PartD() {
    const t = useTime();
    if (t < T.almost - 1 || t > voEnd(18) + 2) return null;
    const e2 = edge2();
    const openK = ease(t, T.almost + 0.15, 0.5, (x) => x);
    // the name it almost had: a ring, a question
    const ring = ease(t, T.almost - 0.15, 0.4) * (1 - ease(t, T.s16 + 0.4, 0.3));
    // row 2: relentles.com → the for-sale window
    const p2 = pop(t, T.other - 0.6, 0.4);
    const p2Pts = curve([A_END.pill.left + pillW(URL2, 34), B2.cy], [e2.left - 6, B2.cy], 0);
    const p2Draw = ease(t, T.other - 0.4, 0.7);
    // row 3: the other typos → parked
    const deadEnd = ease(t, T.notOne - 0.1, 0.3);
    const still = rise(t, T.still - 0.1, 0.45, 18);
    const spelling = rise(t, T.spelling - 0.15, 0.45, 18);
    const th = aThread();
    return (
        <>
            {/* the second window, in the world (the camera dives into it) */}
            <div style={{ position: 'absolute', left: B2.cx - BW / 2, top: B2.cy - BH / 2, width: BW, height: BH, transform: `scale(${(B2.s * (0.8 + 0.2 * back(openK, 1.4))).toFixed(5)})`,
                transformOrigin: '50% 50%', opacity: Math.min(1, openK * 2) }}>
                <Window t={t} />
            </div>
            {ring > 0 && (
                <div style={{ position: 'absolute', left: A_END.pill.left - 14, top: A_END.pill.y - 48, width: A_END.pill.right - A_END.pill.left + 28, height: 96, borderRadius: 48,
                    border: `4px solid ${C.lblue}`, opacity: ring, transform: `scale(${1.15 - 0.15 * ring})` }} />
            )}
            {ring > 0 && ['relentles.com', 'relentlss.com', 'relentess.com'].map((d, i) => (
                <div key={d} style={{ position: 'absolute', left: A_END.pill.left + 10 + i * 40, top: A_END.pill.y + 90 + i * 74, fontSize: 30, fontWeight: 500, color: C.lblue,
                    opacity: ring * (0.55 - i * 0.12) * ease(t, T.almost + i * 0.12, 0.35), whiteSpace: 'nowrap' }}>{d} <span style={{ fontWeight: 800 }}>?</span></div>
            ))}

            {/* row 2 */}
            <Thread pts={p2Pts} draw={p2Draw} color="#5B6676" width={6} end="dead" />
            <DomainPill x={A_END.pill.left} y={B2.cy} text={<span style={{ display: 'inline-flex', alignItems: 'baseline' }}>relentles<span style={{ color: C.orange, fontWeight: 800, margin: '0 0.08em' }}>‸</span>.com</span>} size={34} style={p2} />
            {/* row 3 */}
            {ROW3.map(([d, y], i) => {
                const a = T.typos - 0.15 + i * 0.18;
                const pts = curve([A_END.pill.left + pillW(d, 28), y], [2330, y], 0);
                const card = pop(t, T.parked - 0.2 + i * 0.12, 0.4);
                return (
                    <div key={d}>
                        <Thread pts={pts} draw={ease(t, a + 0.2, 0.6)} color="#5B6676" width={5} end={deadEnd > 0.5 ? 'dead' : undefined} />
                        <DomainPill x={A_END.pill.left} y={y} text={d} size={28} style={pop(t, a, 0.35)} />
                        <div style={{ position: 'absolute', left: 2340, top: y - 44, width: 380, height: 88, borderRadius: 14, background: '#E9EDF2', boxShadow: '0 12px 26px rgba(0,0,0,0.3)', padding: '16px 20px', boxSizing: 'border-box', ...card, transformOrigin: '0 50%' }}>
                            <div style={{ fontSize: 20, fontWeight: 700, color: C.ink2 }}>Parked page</div>
                            <div style={{ marginTop: 10, display: 'flex', gap: 8 }}>{[110, 70, 130].map((w, j) => <div key={j} style={{ width: w, height: 10, borderRadius: 5, background: '#C9D2DE' }} />)}</div>
                        </div>
                    </div>
                );
            })}
            {deadEnd > 0 && (
                <div style={{ position: 'absolute', left: 2800, top: 1790, fontSize: 48, fontWeight: 800, color: C.red, opacity: deadEnd, whiteSpace: 'nowrap' }}>0 of 4 lead to Amazon</div>
            )}
            {/* row 1, the kept name, pulses; the two lines */}
            <Pulses pts={th} t={t} from={T.still - 0.2} to={voEnd(18)} every={0.7} />
            <div style={{ position: 'absolute', left: 1480, top: 360, fontSize: 84, fontWeight: 800, letterSpacing: '-0.035em', whiteSpace: 'nowrap', ...still }}>Still the address.</div>
            <div style={{ position: 'absolute', left: 2890, top: 1370, fontSize: 64, fontWeight: 800, letterSpacing: '-0.03em', whiteSpace: 'nowrap', color: C.soft, ...spelling }}>Not every spelling.</div>
            <div style={{ position: 'absolute', left: 2800, top: 1860, fontSize: 22, color: C.soft, opacity: deadEnd, whiteSpace: 'nowrap' }}>registry and traces checked {CHECKED}</div>
        </>
    );
}
