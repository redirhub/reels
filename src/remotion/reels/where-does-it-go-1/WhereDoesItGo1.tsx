/* "Where Does It Go? #1 · relentless.com" — 16:9, YouTube W50, script v3 (Dec 9, after Leo's notes on the rough cut).
   One continuous world instead of a slideshow: a dark navy place where a blue thread runs from name to name and the
   camera follows it (world.tsx). Built part by part; this build holds part A (Opening.tsx), for Leo to judge the
   direction before the rest is animated. Every visual is a function of time, keyed to her words (timeline.ts).
   Sound: Sarah's voiceover (public/audio/where-does-it-go-1-vo.mp3, voiceover/build_vo.py) and two effects on story
   beats, over Leo's track: "Mysterious Electronic Pulse Beat Instrumental" (UniqueCreativeAudio, Pixabay 250411), fitted
   and ducked by scripts/yt/bed-build.py into public/audio/where-does-it-go-1-bed.mp3 (played at volume 1). */
import { loadFont } from '@remotion/fonts';
import { AbsoluteFill, Html5Audio, staticFile } from 'remotion';
import { Sfx, type SfxCue, type SfxSample } from '../../components/Sfx';
import { Opening } from './Opening';
import { TOTAL, word } from './timeline';
import { C } from './world';

// Inter (OFL), the film's only face.
if (typeof document !== 'undefined') loadFont({ family: 'Inter', url: staticFile('fonts/inter-latin-wght-normal.woff2'), weight: '100 900', format: 'woff2' });

export const WHERE_DOES_IT_GO_1_SECONDS = TOTAL;

const own = (name: string, seconds: number, onset = 0): SfxSample => ({ name, src: `audio/where-does-it-go-1/${name}.wav`, seconds, onset });
/** Story beats only, files from the audio library (youtube/01_library/audio/audio-library.md, W50). */
export const CUES: readonly SfxCue[] = [
    [word(2, 'amazon') - 0.32, own('pop', 0.25), 0.35], // Amazon's page lands
    [word(3, 'owns') + 0.05, own('stamp', 0.5), 0.3], // the record: held by Amazon
];

export function WhereDoesItGo1() {
    return (
        <AbsoluteFill style={{ background: C.navy, fontFeatureSettings: "'tnum' 1, 'cv11' 1", WebkitFontSmoothing: 'antialiased' }}>
            <Html5Audio src={staticFile('audio/where-does-it-go-1-vo.mp3')} />
            <Html5Audio src={staticFile('audio/where-does-it-go-1-bed.mp3')} />
            <Sfx cues={CUES} />
            <Opening />
        </AbsoluteFill>
    );
}
