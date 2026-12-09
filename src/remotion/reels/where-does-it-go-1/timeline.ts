/* Timing for "Where Does It Go? #1" (script v3). Word times come from the voice: voiceover/timings.json, written by
   voiceover/build_vo.py from the picked takes. Animation reads words, never seconds, so a re-take moves the picture
   with the voice. */
import timings from '../../../../youtube/02_videos/2026-W50_amazon-typo-domains/voiceover/timings.json';

type Word = { w: string; s: number; e: number };
type Beat = { n: number; at: number; end: number; voStart: number; voEnd: number; words: Word[] };
const BEATS = timings.beats as Beat[];
const beat = (n: number) => {
    const b = BEATS.find((x) => x.n === n);
    if (!b) throw new Error(`beat ${n} is not in the voice yet`);
    return b;
};

/** Film length in seconds (whole seconds: the bed's music.json duration must match). */
export const TOTAL = Math.ceil(timings.total);
export const at = (n: number) => beat(n).at;
export const voStart = (n: number) => beat(n).voStart;
export const voEnd = (n: number) => beat(n).voEnd;
const key = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, '');
const hit = (n: number, w: string, k: number) => {
    const hits = beat(n).words.filter((x) => key(x.w) === key(w));
    if (!hits[k]) throw new Error(`beat ${n} has no word "${w}" (#${k + 1})`);
    return hits[k];
};
/** Start of the k-th word of beat n matching `w` (as spoken: "relentless", "dot", "com"). Throws if a take drops it. */
export const word = (n: number, w: string, k = 0) => hit(n, w, k).s;
export const wordEnd = (n: number, w: string, k = 0) => hit(n, w, k).e;
