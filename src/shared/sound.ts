/** Synthesized Web Audio feedback for correct and incorrect quiz answers. */
const SOUND_KEY = 'nam-y:sound:v1';

let audioCtx: AudioContext | null = null;

function getAudioContext(): AudioContext | null {
  if (typeof window === 'undefined') return null;
  if (audioCtx) return audioCtx;
  const Ctor = window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
  if (!Ctor) return null;
  audioCtx = new Ctor();
  return audioCtx;
}

export function isSoundEnabled(): boolean {
  try {
    return typeof localStorage !== 'undefined' ? localStorage.getItem(SOUND_KEY) !== 'off' : true;
  } catch {
    return true;
  }
}

export function setSoundEnabled(enabled: boolean): void {
  try {
    localStorage.setItem(SOUND_KEY, enabled ? 'on' : 'off');
  } catch {
    // Ignore storage errors when browser storage is blocked
  }
}

export function toggleSound(): boolean {
  const next = !isSoundEnabled();
  setSoundEnabled(next);
  return next;
}

function scheduleTone(
  ctx: AudioContext,
  freq: number,
  type: OscillatorType,
  startOffset: number,
  duration: number,
  peakGain = 0.14
): void {
  const start = ctx.currentTime + startOffset;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, start);

  gain.gain.setValueAtTime(0.0001, start);
  gain.gain.linearRampToValueAtTime(peakGain, start + 0.015);
  gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);

  osc.connect(gain);
  gain.connect(ctx.destination);
  osc.start(start);
  osc.stop(start + duration + 0.02);
}

/** Play an ascending chime on correct answers or a gentle descending tone on wrong answers. */
export function playAnswerSound(outcome: 'correct' | 'incorrect'): void {
  if (!isSoundEnabled() || typeof window === 'undefined') return;
  try {
    const ctx = getAudioContext();
    if (!ctx) return;
    if (ctx.state === 'suspended') {
      void ctx.resume().catch(() => {});
    }
    if (outcome === 'correct') {
      scheduleTone(ctx, 523.25, 'sine', 0, 0.14, 0.14);
      scheduleTone(ctx, 659.25, 'sine', 0.075, 0.15, 0.14);
      scheduleTone(ctx, 783.99, 'triangle', 0.15, 0.17, 0.13);
    } else {
      scheduleTone(ctx, 260, 'triangle', 0, 0.15, 0.14);
      scheduleTone(ctx, 196, 'triangle', 0.11, 0.19, 0.14);
    }
  } catch {
    // Headless or restricted audio contexts should never break quiz flow
  }
}
