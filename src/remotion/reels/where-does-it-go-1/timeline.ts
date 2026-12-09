/* Timing for "Where Does It Go? #1". Beat and word times come from the voice: voiceover/timings.json, written by
   voiceover/build_vo.py from the picked takes. Scenes read words, never seconds, so a re-take moves the picture with
   the voice. */
import timings from '../../../../youtube/02_videos/2026-W50_amazon-typo-domains/voiceover/timings.json';

type Word = { w: string; s: number; e: number };
type Beat = { n: number; at: number; end: number; voStart: number; voEnd: number; words: Word[] };
const BEATS = timings.beats as Beat[];

/** Film length in seconds (the sign-off holds to the last frame). */
export const TOTAL = Math.ceil(timings.total); // whole seconds: the bed (music.json duration) must match
export const at = (n: number) => BEATS[n - 1].at;
export const end = (n: number) => BEATS[n - 1].end;
export const voStart = (n: number) => BEATS[n - 1].voStart;
export const voEnd = (n: number) => BEATS[n - 1].voEnd;
const key = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, '');
/** Start of the k-th word of beat n matching `w` (as spoken: "relentless", "dot", "com"). Throws if a take drops it. */
export function word(n: number, w: string, k = 0): number {
    const hits = BEATS[n - 1].words.filter((x) => key(x.w) === key(w));
    if (!hits[k]) throw new Error(`beat ${n} has no word "${w}" (#${k + 1})`);
    return hits[k].s;
}
export function wordEnd(n: number, w: string, k = 0): number {
    const hits = BEATS[n - 1].words.filter((x) => key(x.w) === key(w));
    if (!hits[k]) throw new Error(`beat ${n} has no word "${w}" (#${k + 1})`);
    return hits[k].e;
}
/** A chapter card's window: the breath between the last words of one chapter and the first of the next. */
const card = (n: number): [number, number] => [voEnd(n - 1) + 0.35, voStart(n) - 0.12];

/** Scene windows on the film clock, in film order (keyframes.md, pass 3). Each runs to the next one's start. */
const STARTS: [string, number][] = [
    ['Hook', 0],
    ['Glitch', at(3)],
    ['Since', word(3, 'somebody') + 0.1],
    ['SeriesTitle', at(4)],
    ['Ch1', card(5)[0]],
    ['Cadabra', at(5)],
    ['Cadaver', at(6)],
    ['Relentless', at(7)],
    ['Chose', at(8)],
    ['ThenNow', word(8, 'but') - 0.12],
    ['Plane', word(9, 'note') - 0.35],
    ['FaceDown', at(10)],
    ['Ch2', card(11)[0]],
    ['Flip', at(11)],
    ['SwingTag', at(12)],
    ['Receipt', at(13)],
    ['Collecting', at(14)],
    ['Holder', word(14, 'we') - 0.15],
    ['OwnDoor', word(14, 'the') - 0.12],
    ['Bookmall', at(15)],
    ['PickUp', at(16)],
    ['Ch3', card(17)[0]],
    ['Typos', at(17)],
    ['MissingO', at(19)],
    ['Stamps', word(19, 'dot', 2) - 0.15],
    ['Map', wordEnd(19, 'cameroon') + 0.35],  // Cameroon on the map, into "In 2018,"
    ['Clipping', word(20, 'found') - 0.2],    // the researcher's clipping on "…found more than a thousand dot C-M domains"
    ['Targeted', at(21)],
    ['Locks', at(22)],
    ['Boxes', at(23)],
    ['Taxi', at(24)],
    ['Home301', at(25)],
    ['Checker', at(26)],
    ['Dashboard', at(27)],
    ['Epilogue', card(28)[0]],
    ['ExtraE', at(28)],
    ['Guards', at(30)],
    ['Callback', word(30, 'not') - 0.15],
    ['SignOff', at(31)],
];
export type SceneKey = (typeof STARTS)[number][0];
export const SCENES: { key: string; from: number; to: number }[] = STARTS.map(([key, from], i) => ({ key, from, to: i + 1 < STARTS.length ? STARTS[i + 1][1] : TOTAL }));
export const sceneOf = (key: string) => SCENES.find((s) => s.key === key)!;
/** The Dictionary insert inside the Relentless scene: from "Relentless" to just before "registered" (2-3 s). */
/** The dictionary insert: from "Relentless", held 2.4 s (text-hold rule), over the start of "He registered…". */
export const dictWindow = (): [number, number] => [word(7, 'relentless') - 0.1, word(7, 'relentless') + 2.3];
