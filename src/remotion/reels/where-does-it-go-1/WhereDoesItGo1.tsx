/* "Where Does It Go? #1 · relentless.com" — 16:9, YouTube W50, rough cut (Dec 9). A trace: type relentless.com, land
   on Amazon, follow the names Amazon kept, the ones it let go, and the typos it guards; then the viewer's own names.
   Scenes are <Sequence>s over windows keyed to her words (timeline.ts, from voiceover/timings.json); each is an approved
   W50 v3 key frame (frames.gen.tsx) plus motion (scenes.tsx). Every visual is a function of time.
   Sound: Sarah's voiceover (public/audio/where-does-it-go-1-vo.mp3, voiceover/build_vo.py: eleven_v4 passages, never
   stretched), a placeholder generated pad under it (…-bed.mp3, scripts/yt/bed-build.py; Leo picks the real track) and
   a few effects on story beats (sound roles below; files logged in youtube/01_library/audio/audio-library.md). */
import { loadFont } from '@remotion/fonts';
import { AbsoluteFill, Html5Audio, Sequence, staticFile, useVideoConfig } from 'remotion';
import { Sfx, type SfxCue, type SfxSample } from '../../components/Sfx';
import { SCENE_COMPONENTS } from './scenes';
import { SCENES, TOTAL, word, wordEnd } from './timeline';

// Inter (OFL), the film's only face.
if (typeof document !== 'undefined') loadFont({ family: 'Inter', url: staticFile('fonts/inter-latin-wght-normal.woff2'), weight: '100 900', format: 'woff2' });

export const WHERE_DOES_IT_GO_1_SECONDS = TOTAL;

const own = (name: string, seconds: number, onset = 0): SfxSample => ({ name, src: `audio/where-does-it-go-1/${name}.wav`, seconds, onset });
/** Roles: arrive (a soft pop: the thing we traced turns up), stamp (a seal lands), dead (one low tone: a dead end),
    home (the signature chime, once: everything points home). No whooshes, clicks or typing. */
const SOUND = {
    arrive: own('pop', 0.25),        // Pixabay joe_bou_khalil "Micro Transient Balloon Burst" (library)
    stamp: own('stamp', 0.5),        // generated (scripts/audio/sfx.py: snap)
    dead: own('denied', 0.48, 0.023), // Pixabay vadim_makes_sound "UI Error Denied 4" (library)
    home: own('fixed', 0.98, 0.036),  // Mixkit 766 "Alert Quick Chime" (library)
};
export const CUES: readonly SfxCue[] = [
    [word(2, 'amazon') - 0.3, SOUND.arrive, 0.35],      // relentless.com lands on Amazon
    [word(14, 'amazon'), SOUND.stamp, 0.4],             // "…Amazon." the holder's stamp
    [word(15, 'error') - 0.15, SOUND.dead, 0.3],        // bookmall.com ends on an error page
    [word(19, 'cameroon'), SOUND.stamp, 0.4],           // the .cm postmark lands on "Cameroon"
    [word(25, 'three-oh-one') - 0.1, SOUND.home, 0.42], // every name points home with a 301
    [wordEnd(29, 'nothing') + 0.7, SOUND.dead, 0.32],  // the red X presses itself, a beat after "Nothing."
];

export function WhereDoesItGo1() {
    const { fps } = useVideoConfig();
    return (
        <AbsoluteFill style={{ background: '#17181C', fontFamily: "'Inter', system-ui, sans-serif", fontFeatureSettings: "'tnum' 1, 'cv11' 1", WebkitFontSmoothing: 'antialiased' }}>
            <Html5Audio src={staticFile('audio/where-does-it-go-1-vo.mp3')} />
            <Html5Audio src={staticFile('audio/where-does-it-go-1-bed.mp3')} />
            <Sfx cues={CUES} />
            {SCENES.map(({ key, from, to }) => {
                const C = SCENE_COMPONENTS[key];
                const a = Math.round(from * fps);
                // runs 0.3 s into the next scene, which lays its room over it (a cover, never a double exposure)
                return <Sequence key={key} from={a} durationInFrames={Math.max(1, Math.round(Math.min(to + 0.3, TOTAL) * fps) - a)} name={key}><C /></Sequence>;
            })}
        </AbsoluteFill>
    );
}
