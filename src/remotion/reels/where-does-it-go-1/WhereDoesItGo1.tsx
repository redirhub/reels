/* "Where Does It Go? #1 · relentless.com" — 16:9, YouTube W50, script v3 (Dec 9, after Leo's notes on the rough cut).
   One continuous world instead of a slideshow: a dark navy place where a blue thread runs from name to name and the
   camera follows it (world.tsx, camera.ts). Parts: A Opening.tsx, B PartB.tsx, C PartC.tsx, D PartD.tsx, E-F PartEF.tsx. Every visual is a function of time, keyed to her words (timeline.ts).
   Sound: Sarah's voiceover (public/audio/where-does-it-go-1-vo.mp3, voiceover/build_vo.py) and two effects on story
   beats, over Leo's track: "Mysterious Electronic Pulse Beat Instrumental" (UniqueCreativeAudio, Pixabay 250411), fitted
   and ducked by scripts/yt/bed-build.py into public/audio/where-does-it-go-1-bed.mp3 (played at volume 1). */
import { loadFont } from '@remotion/fonts';
import { AbsoluteFill, Html5Audio, staticFile } from 'remotion';
import { Sfx, type SfxCue, type SfxSample } from '../../components/Sfx';
import { camera } from './camera';
import { Opening } from './Opening';
import { PartB } from './PartB';
import { PartC } from './PartC';
import { PartD } from './PartD';
import { PartEF } from './PartEF';
import { TOTAL, word, wordEnd } from './timeline';
import { C, Floor, FONT } from './world';
import { useTime } from '../../lib/anim';

// Inter (OFL), the film's only face.
if (typeof document !== 'undefined') loadFont({ family: 'Inter', url: staticFile('fonts/inter-latin-wght-normal.woff2'), weight: '100 900', format: 'woff2' });

export const WHERE_DOES_IT_GO_1_SECONDS = TOTAL;

const own = (name: string, seconds: number, onset = 0): SfxSample => ({ name, src: `audio/where-does-it-go-1/${name}.wav`, seconds, onset });
/** Story beats only, files from the audio library (youtube/01_library/audio/audio-library.md, W50). */
export const CUES: readonly SfxCue[] = [
    [word(2, 'amazon') - 0.32, own('pop', 0.25), 0.35], // Amazon's page lands
    [word(3, 'owns') + 0.05, own('stamp', 0.5), 0.3], // the record: held by Amazon
    [wordEnd(6, 'cadaver') + 0.15, own('denied', 0.48, 0.023), 0.26], // Cadabra struck: a dead end
    [word(7, 'registered') - 0.05, own('pop', 0.25), 0.3], // relentless.com, registered
    [word(11, 'lands') - 0.1, own('fixed', 0.98, 0.036), 0.34], // every typo lands home
    [word(17, 'not'), own('stamp', 0.5), 0.4], // NOT AMAZON
    [word(17, 'not', 1) - 0.1, own('denied', 0.48, 0.023), 0.26], // 0 of 4 lead to Amazon
    [word(22, 'padlock') - 0.1, own('fixed', 0.98, 0.036), 0.4], // pointed home, padlock on
];

export function WhereDoesItGo1() {
    return (
        <AbsoluteFill style={{ background: C.navy, overflow: 'hidden', fontFamily: FONT, color: C.white, fontFeatureSettings: "'tnum' 1, 'cv11' 1", WebkitFontSmoothing: 'antialiased' }}>
            <Html5Audio src={staticFile('audio/where-does-it-go-1-vo.mp3')} />
            <Html5Audio src={staticFile('audio/where-does-it-go-1-bed.mp3')} />
            <Sfx cues={CUES} />
            <Floor />
            <World />
        </AbsoluteFill>
    );
}

/** One world, one camera: every part is placed in world coordinates and the camera (camera.ts) moves over them. */
function World() {
    const t = useTime();
    const c = camera(t);
    return (
        <AbsoluteFill style={{ transform: `translate(${(960 - c.x * c.z).toFixed(2)}px, ${(540 - c.y * c.z).toFixed(2)}px) scale(${c.z.toFixed(5)})`, transformOrigin: '0 0', overflow: 'visible' }}>
            <Opening />
            <PartB />
            <PartC />
            <PartD />
            <PartEF />
        </AbsoluteFill>
    );
}
