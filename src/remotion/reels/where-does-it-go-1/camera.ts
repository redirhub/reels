/* The camera of "Where Does It Go? #1": one shot through one world. Keyframes are [time, x, y, zoom]: at `time` the
   camera starts moving to look at world point (x, y) at `zoom`, arriving `d` seconds later (ease in and out); between
   moves it holds. Part A moves its own elements; the camera takes over when part B begins. Times come from her words. */
import { at, voEnd, word } from './timeline';

type Key = { t: number; d: number; x: number; y: number; z: number };
const K = (t: number, d: number, x: number, y: number, z: number): Key => ({ t, d, x, y, z });
const inOut = (k: number) => (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);

export const SHOTS = {
    b: [960, 1450, 1], // part B: 1994, below the title
    home: [2010, 560, 0.95], // relentless.com → Amazon, the thread from part A
    people: [1640, 560, 0.78], // people typing the name (Amazon's whole door in frame)
    typos: [2620, 600, 0.8], // Amazon's typos around its door
    dotcom: [4300, 560, 1], // amazon.com loses its o
    map: [4300, 1720, 1], // Cameroon
    mapIn: [4300, 1700, 1.07], // a slow push-in while the research builds
    almost: [1950, 560, 0.95], // back to the name it almost had
    inside: [2530, 1420, 1 / (0.34 * 1.07)], // inside a second browser, below Amazon's (it fills the frame)
    parked: [2010, 1230, 0.56], // three rows: kept, for sale, parked
    wide: [2030, 1180, 0.6], // the whole story of the name (a slow push)
    yours: [2000, 2640, 1], // your names
    checker: [3440, 2640, 1], // the Redirect Checker
    fixed: [2120, 2640, 0.84], // your names, pointed home
    end: [2300, 3760, 1], // the end card
} as const;

const keys = (): Key[] => {
    const s = (k: keyof typeof SHOTS, t: number, d: number) => { const [x, y, z] = SHOTS[k]; return K(t, d, x, y, z); };
    return [
        K(0, 0, 960, 540, 1),
        s('b', word(5, 'amazon') - 0.45, 1.2), // hold on the title and 1994 through "Because in 1994"
        s('home', word(8, 'picked') - 0.35, 1.1),
        s('people', at(10) - 0.1, 0.9),
        s('typos', at(11) - 0.1, 1.1),
        s('dotcom', at(12) - 0.3, 1.4),
        s('map', word(12, 'internet') - 0.5, 1.1),
        s('mapIn', at(13) - 0.2, 9.5),
        s('typos', word(14, 'even') - 0.6, 1.4),
        s('almost', word(15, 'wondered') - 0.2, 1.0),
        s('inside', at(16) - 0.25, 1.2),
        s('parked', word(17, 'other') - 0.35, 1.1),
        s('wide', at(18), 1.2),
        s('yours', at(19) - 0.5, 1.2),
        s('checker', word(21, "we're") - 0.5, 1.0),
        s('fixed', at(22) - 0.1, 1.0),
        s('end', voEnd(22) + 0.15, 1.2),
    ];
};
let cache: Key[] | null = null;
export function camera(t: number) {
    const ks = (cache ??= keys());
    let cur = { x: ks[0].x, y: ks[0].y, z: ks[0].z };
    for (let i = 1; i < ks.length; i++) {
        const k = ks[i];
        if (t < k.t) break;
        const e = inOut(Math.min(1, (t - k.t) / k.d));
        // zoom eases in log space, so a dive in or out feels even
        cur = { x: cur.x + (k.x - cur.x) * e, y: cur.y + (k.y - cur.y) * e, z: Math.exp(Math.log(cur.z) + (Math.log(k.z) - Math.log(cur.z)) * e) };
    }
    return cur;
}
