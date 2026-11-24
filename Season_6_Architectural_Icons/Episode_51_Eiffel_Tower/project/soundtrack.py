"""Original chamber-orchestral score and synthesized Paris sound design."""
from pathlib import Path
import wave

import numpy as np

RATE = 24000
DURATION = 179
SAMPLES = RATE * DURATION
SEED = 51001889


def wav(path, samples):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".partial.wav")
    with wave.open(str(temporary), "wb") as out:
        out.setnchannels(2)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes((np.clip(samples, -.95, .95) * 32767).astype("<i2").tobytes())
    temporary.replace(path)


def make(here):
    here = Path(here)
    score = here / "audio/music/eiffel_score.wav"
    effects = here / "audio/sound_effects/eiffel_foley.wav"
    bed = here / "audio/music/eiffel_original_mix_bed.wav"
    if all(p.is_file() for p in (score, effects, bed)):
        return bed

    rng = np.random.default_rng(SEED)
    full = np.arange(SAMPLES, dtype=np.float32) / RATE
    music = np.zeros((SAMPLES, 2), dtype=np.float32)
    foley = np.zeros_like(music)
    section_shape = np.interp(
        full, [0, 1.5, 3, 14, 18, 25, 35, 64, 70, 88, 100, 110, 122, 124, 133, 136, 148, 166, 174, 178.5, 179],
        [0, 0, .14, .23, .66, .56, .33, .41, .18, .30, .24, .46, .67, .97, 1, .49, .34, .23, .14, 0, 0],
    )

    def add(track, t, seconds, gain, pan, signal):
        start = int(t * RATE)
        n = min(int(seconds * RATE), SAMPLES - start)
        local = np.arange(n, dtype=np.float32) / RATE
        event = gain * signal(local, n)
        track[start:start+n, 0] += event * (1 - .44 * pan)
        track[start:start+n, 1] += event * (.56 + .44 * pan)

    def bowed(note, release):
        hz = 440 * 2**((note-69)/12)
        def oscillator(t, n):
            env = np.minimum(1, t/1.4) * np.minimum(1, (n/RATE-t)/release)
            phase = 2*np.pi*hz*t + .13*np.sin(2*np.pi*.31*t)
            return env * (.63*np.sin(phase) + .22*np.sin(2*phase+.12) + .09*np.sin(3*phase)
                          + .11*np.sin(2*np.pi*(hz*1.003)*t))
        return oscillator

    def piano(note):
        hz = 440 * 2**((note-69)/12)
        def oscillator(t, n):
            phase = 2*np.pi*hz*t
            return (1-np.exp(-t*95)) * (.75*np.sin(phase)*np.exp(-t*.86)
                                     + .21*np.sin(phase*2.002)*np.exp(-t*2)
                                     + .09*np.sin(phase*3.006)*np.exp(-t*4.1)) * np.minimum(1,(n/RATE-t)/.25)
        return oscillator

    harmony = [(43,50,55,62,70), (46,53,57,62,65), (39,46,55,62,67), (45,50,54,60,67)]
    quiet = [(43,50,55,62), (46,53,57,65), (39,46,55,62), (43,50,58,62)]
    climax = {120:(38,45,54,60,62), 127:(43,50,55,59,67,74), 134:(48,55,59,62,67)}
    for index, start in enumerate([*range(0,120,8),*climax,144,152,160,168]):
        chord = climax.get(start) or (quiet if 64 <= start < 100 or start >= 144 else harmony)[index%4]
        for voice, note in enumerate(chord):
            level = .050 if voice==0 else .031
            add(music, start + .22*voice,11,level,.18+.155*voice,bowed(note,2.9))
        if 16 <= start <= 56 or 104 <= start <= 134:
            for voice, note in enumerate(chord[1:]):
                add(music, start+.95+.3*voice,9,.019,.75-.15*voice,bowed(note+12,2.7))

    notes = [(4.6,67),(7.2,65),(11.6,62),(15.8,57),(19.0,67),(22.1,70),(28.6,74),
             (35.4,69),(43.6,67),(49.9,65),(55.4,62),(65.7,58),
             (72.3,62),(76.8,67),(82.0,65),(88.1,58),(95.2,62),
             (103.8,67),(110.0,65),(116.4,69),(121.0,74),(125.3,78),(129.8,79),(132.8,83),
             (138.3,74),(148.4,71),(153.0,69),(160.5,67),(166.6,62),(173.7,67)]
    for t,note in notes:
        add(music,t,5,.049,.46,piano(note))
        add(music,t+.29,4,.012,.75,piano(note))
    for t,note in [(122.1,66),(124.1,69),(127.5,71),(130.0,74),(133.2,79),(136.4,74),(169.5,59),(172,67)]:
        add(music,t,4.7,.028,.71,bowed(note,1.75))

    def pulse(t,n):
        return (1-np.exp(-t*190))*np.sin(2*np.pi*(40*t+8*(1-np.exp(-10*t))))*np.exp(-2.3*t)

    add(foley,0,1.25,.14,.5,pulse)
    for t,gain in [(18,.055),(25,.035),(100,.025),(118,.029),(124,.080),(130,.046)]:
        add(music,t,1.6,gain,.5,pulse)
    music *= section_shape[:, None]

    for channel in (0,1):
        noise = rng.normal(0,1,SAMPLES).astype(np.float32)
        wind = np.convolve(noise, np.ones(116, dtype=np.float32)/116, mode="same")
        foley[:,channel] += wind * (0.025 + .010*np.sin(2*np.pi*.13*full+channel))
        for start, end in [(3,8), (31,39), (102,108), (142,165)]:
            a,b = int(start*RATE), int(end*RATE)
            x = full[a:b] - start
            murmur = np.convolve(noise[a:b], np.ones(57, dtype=np.float32)/57, mode="same")
            fade = np.minimum(1,x)*np.minimum(1,end-start-x)
            foley[a:b,channel] += .033*murmur*(.66+.34*np.sin(2*np.pi*.42*x)**2)*fade

    def footstep(t,n):
        return rng.normal(0,.3,n)*np.exp(-32*t) + .4*np.sin(2*np.pi*85*t)*np.exp(-48*t)
    for index,t in enumerate([3.65,4.2,4.67,5.1,146.2,147.1,147.8,148.6]):
        add(foley,t,.23,.035,.35+.3*(index%2),footstep)

    def iron_tap(t,n):
        tone = np.sin(2*np.pi*915*t)+.39*np.sin(2*np.pi*1471*t)
        return (1-np.exp(-t*800))*np.exp(-t*52)*(.5*tone+.25*rng.normal(0,1,n))
    for index,t in enumerate([78.4,79.1,82.4,85.65,86.45,86.91,88.2,88.96,90.13,90.8,94.28,95.1]):
        add(foley,t,.24,.042 if t<92 else .022,.36+.31*(index%2),iron_tap)

    def telegraph(t,n):
        return np.sin(2*np.pi*520*t)*np.minimum(t/.008,1)*np.minimum((n/RATE-t)/.02,1)
    for t,duration in [(111.3,.09),(111.55,.23),(112.12,.095),(112.34,.095)]:
        add(foley,t,duration,.011,.57,telegraph)

    foley *= np.clip((178.55-full)/2,0,1)[:,None]
    wav(score,music)
    wav(effects,foley)
    wav(bed,music+foley)
    return bed
