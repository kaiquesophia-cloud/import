import React from 'react';
import {
  AbsoluteFill,
  Series,
  Audio,
  Img,
  staticFile,
  useCurrentFrame,
  interpolate,
  spring,
  useVideoConfig,
  Easing,
} from 'remotion';

// ============ brand ============
const NAVY1 = '#0c0c0d';
const NAVY2 = '#1f1d1c';
const ORANGE = '#F68C11';
const ORANGE2 = '#FFB25C';
const BLUE = '#D16527';
const GREEN = '#36d07a';
const RED = '#ff5b4d';
const GREY = '#9a9590';
const WHITE = '#ffffff';
const MUTED = '#cfc9c2';
const FONT = 'Inter, "Segoe UI", system-ui, Arial, sans-serif';

const fmt = (n: number) => Math.round(n).toLocaleString('pt-BR');

// scene durations in frames (@30fps) — refined to narration clips b1..b9
// [0]=Intro(logo, sem áudio), [1..9]=Hook/Method/Pages/Serp/Visibilidade/Trafego/Conversao/Dor/Cta (b1..b9)
export const DURATIONS = [88, 283, 389, 358, 387, 401, 294, 409, 312, 274];
export const TOTAL = DURATIONS.reduce((a, b) => a + b, 0);

// ============ data (reais) ============
// Google Search Console, veloceautospecialista.com.br, por semana (seg–dom).
// 1ª semana completa medida = 19/10/2026; última semana completa = 14/12/2026.
const WEEKS = ['19/10', '26/10', '2/11', '9/11', '16/11', '23/11', '30/11', '7/12', '14/12'];
const IMPRESSIONS = [3206, 2699, 3935, 5041, 4975, 8600, 9805, 21635, 27210];
const CLICKS = [18, 8, 15, 18, 17, 36, 40, 100, 146];

// ============ animated background (continuous) ============
const BLOBS = [
  { x: 22, y: 24, c: 'rgba(246,140,17,0.20)', s: 640, sp: 0.5, ph: 0 },
  { x: 80, y: 72, c: 'rgba(209,101,39,0.18)', s: 700, sp: 0.35, ph: 2 },
  { x: 66, y: 14, c: 'rgba(255,193,94,0.13)', s: 520, sp: 0.62, ph: 4 },
  { x: 14, y: 82, c: 'rgba(255,255,255,0.05)', s: 480, sp: 0.45, ph: 1.5 },
];
const PTS = Array.from({ length: 30 }, (_, i) => ({
  x: (i * 37) % 100,
  y: (i * 53) % 100,
  s: 2 + ((i * 13) % 4),
  sp: 0.3 + ((i * 7) % 10) / 12,
  dl: i * 9,
}));

const AnimatedBg: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ overflow: 'hidden' }}>
      {BLOBS.map((b, i) => {
        const x = b.x + Math.sin(f * 0.01 * b.sp + b.ph) * 6;
        const y = b.y + Math.cos(f * 0.012 * b.sp + b.ph) * 6;
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: `${x}%`,
              top: `${y}%`,
              width: b.s,
              height: b.s,
              marginLeft: -b.s / 2,
              marginTop: -b.s / 2,
              borderRadius: '50%',
              background: `radial-gradient(circle, ${b.c} 0%, transparent 70%)`,
              filter: 'blur(30px)',
            }}
          />
        );
      })}
      {PTS.map((p, i) => {
        const y = (((p.y - (f * p.sp * 0.12)) % 110) + 110) % 110;
        const tw = 0.3 + 0.7 * Math.abs(Math.sin((f + p.dl) / 22));
        return (
          <div
            key={i}
            style={{
              position: 'absolute',
              left: `${p.x}%`,
              top: `${y}%`,
              width: p.s,
              height: p.s,
              borderRadius: '50%',
              background: '#ffc98a',
              opacity: tw * 0.45,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

const Vignette: React.FC = () => (
  <AbsoluteFill
    style={{
      boxShadow: 'inset 0 0 420px rgba(0,0,0,0.75)',
      pointerEvents: 'none',
    }}
  />
);

// ============ kinetic text ============
const Rise: React.FC<{ children: React.ReactNode; delay?: number; dy?: number }> = ({ children, delay = 0, dy = 26 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f - delay, fps, config: { damping: 200, mass: 0.9 } });
  return (
    <span
      style={{
        display: 'inline-block',
        opacity: s,
        transform: `translateY(${(1 - s) * dy}px)`,
        filter: `blur(${(1 - s) * 5}px)`,
        willChange: 'transform, filter, opacity',
      }}
    >
      {children}
    </span>
  );
};

// words marked with leading * get the accent color
const Kinetic: React.FC<{
  text: string;
  start?: number;
  step?: number;
  size: number;
  weight?: number;
  accent?: string;
  color?: string;
  lh?: number;
  maxWidth?: number;
  align?: 'left' | 'center';
}> = ({ text, start = 0, step = 2.5, size, weight = 800, accent = ORANGE, color = WHITE, lh = 1.12, maxWidth, align = 'left' }) => (
  <div style={{ fontSize: size, fontWeight: weight, lineHeight: lh, maxWidth, textAlign: align }}>
    {text.split(' ').map((w, i) => {
      const acc = w.startsWith('*');
      const clean = w.replace(/\*/g, '');
      return (
        <React.Fragment key={i}>
          <Rise delay={start + i * step}>
            <span style={{ color: acc ? accent : color }}>{clean}</span>
          </Rise>{' '}
        </React.Fragment>
      );
    })}
  </div>
);

const Eyebrow: React.FC<{ children: React.ReactNode; color?: string }> = ({ children, color = ORANGE }) => {
  const f = useCurrentFrame();
  const w = interpolate(f, [4, 22], [0, 44], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16, opacity: interpolate(f, [0, 16], [0, 1], { extrapolateRight: 'clamp' }) }}>
      <div style={{ width: w, height: 4, borderRadius: 4, background: color, boxShadow: `0 0 16px ${color}` }} />
      <div style={{ color, fontWeight: 800, fontSize: 28, letterSpacing: 3, textTransform: 'uppercase' }}>{children}</div>
    </div>
  );
};

const useCount = (to: number, from = 0, start = 12, len = 90) => {
  const f = useCurrentFrame();
  return interpolate(f, [start, start + len], [from, to], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
};

// ============ scene wrapper (transitions) ============
const Scene: React.FC<{
  dur: number;
  audio?: string;
  children: React.ReactNode;
  tint?: string;
  style?: React.CSSProperties;
}> = ({ dur, audio, children, tint, style }) => {
  const f = useCurrentFrame();
  // Opacity stays at 1 across the whole scene: the old fade to/from 0 created a
  // dark gap between every scene (no overlap in a Series), which read as blinking.
  // Softness now comes only from the scale + blur focus-in, which never dims the screen.
  const opacity = 1;
  const enter = interpolate(f, [0, 16], [1.05, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const exit = interpolate(f, [dur - 11, dur], [1, 1.03], { extrapolateLeft: 'clamp' });
  const blur = interpolate(f, [0, 12], [8, 0], { extrapolateRight: 'clamp' });
  const floatY = Math.sin(f / 46) * 3;
  return (
    <AbsoluteFill style={{ opacity }}>
      {audio && <Audio src={staticFile(audio)} />}
      {tint && <AbsoluteFill style={{ background: tint }} />}
      <AbsoluteFill
        style={{
          padding: 92,
          transform: `scale(${enter * exit}) translateY(${floatY}px)`,
          filter: blur > 0.3 ? `blur(${blur}px)` : undefined,
          ...style,
        }}
      >
        {children}
      </AbsoluteFill>
      <div style={{ position: 'absolute', left: 0, top: 0, width: 12, height: '100%', background: tint ? RED : ORANGE, boxShadow: `0 0 24px ${tint ? RED : ORANGE}` }} />
    </AbsoluteFill>
  );
};

const SearchPill: React.FC<{ text: string; cursor?: boolean; width?: number }> = ({ text, cursor, width = 760 }) => (
  <div
    style={{
      width,
      maxWidth: '100%',
      background: 'rgba(23,40,56,0.72)',
      border: '2px solid rgba(90,130,160,0.6)',
      borderRadius: 50,
      padding: '22px 34px',
      display: 'flex',
      alignItems: 'center',
      gap: 20,
      boxShadow: '0 16px 50px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.08)',
    }}
  >
    <svg width="34" height="34" viewBox="0 0 24 24" fill="none">
      <circle cx="11" cy="11" r="7" stroke={GREY} strokeWidth="2.4" />
      <line x1="16.5" y1="16.5" x2="21" y2="21" stroke={GREY} strokeWidth="2.4" strokeLinecap="round" />
    </svg>
    <span style={{ fontSize: 40, color: WHITE }}>
      {text}
      {cursor ? <span style={{ color: ORANGE }}>|</span> : null}
    </span>
  </div>
);

const Cursor: React.FC<{ x: number; y: number; from?: [number, number]; at?: [number, number] }> = ({ x, y, from = [280, 220], at = [70, 115] }) => {
  const f = useCurrentFrame();
  const tx = interpolate(f, at, [from[0], 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const ty = interpolate(f, at, [from[1], 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const r = interpolate(f, [at[1] + 5, at[1] + 35], [0, 150], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const ro = interpolate(f, [at[1] + 5, at[1] + 35], [0.5, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <div style={{ position: 'absolute', left: x, top: y }}>
      <div style={{ position: 'absolute', width: r, height: r, marginLeft: -r / 2, marginTop: -r / 2, borderRadius: '50%', border: `3px solid ${ORANGE}`, opacity: ro }} />
      <svg width="52" height="52" viewBox="0 0 24 24" style={{ transform: `translate(${tx}px, ${ty}px)`, filter: 'drop-shadow(0 4px 6px rgba(0,0,0,.6))' }}>
        <path d="M4 2 L4 20 L9 15 L12 22 L15 20 L12 13 L19 13 Z" fill={WHITE} stroke="#0c0c0d" strokeWidth="1" />
      </svg>
    </div>
  );
};

// ============ 0. INTRO (logo SEO Amplify) ============
const Intro: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 12, mass: 0.9 } });
  const glow = 0.4 + 0.6 * Math.abs(Math.sin(f / 10));
  const sweepO = interpolate(f, [18, 28, 50, 62], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const sweepX = interpolate(f, [18, 62], [-140, 260], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const ring = interpolate(f, [4, 46], [0, 520], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const ringO = interpolate(f, [4, 46], [0.5, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <Scene dur={dur} style={{ justifyContent: 'center', alignItems: 'center' }}>
      <div style={{ position: 'absolute', width: ring, height: ring, borderRadius: '50%', border: `2px solid ${ORANGE}`, opacity: ringO }} />
      <div
        style={{
          position: 'relative',
          transform: `scale(${s})`,
          filter: `blur(${(1 - s) * 8}px) drop-shadow(0 0 ${18 + glow * 34}px rgba(246,140,17,${0.28 + glow * 0.32}))`,
        }}
      >
        <Img src={staticFile('veloce.png')} style={{ height: 190, width: 'auto', display: 'block' }} />
        <div style={{ position: 'absolute', inset: 0, overflow: 'hidden' }}>
          <div
            style={{
              position: 'absolute',
              top: -24,
              bottom: -24,
              left: `${sweepX}%`,
              width: 70,
              background: 'linear-gradient(100deg, transparent, rgba(255,255,255,.55), transparent)',
              transform: 'skewX(-18deg)',
              opacity: sweepO,
            }}
          />
        </div>
      </div>
      <div
        style={{
          marginTop: 42,
          fontSize: 30,
          letterSpacing: 6,
          textTransform: 'uppercase',
          color: MUTED,
          opacity: interpolate(f, [42, 62], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
          transform: `translateY(${interpolate(f, [42, 62], [16, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })}px)`,
        }}
      >
        resultados no Google
      </div>
    </Scene>
  );
};

// ============ 1. HOOK ============
const Hook: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const q = 'problemas mercedes c180';
  const chars = Math.round(interpolate(f, [22, 88], [0, q.length], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }));
  const typing = chars < q.length; // solid caret while typing, no blinking cursor
  return (
    <Scene dur={dur} audio="b1.mp3" style={{ justifyContent: 'center', alignItems: 'center', textAlign: 'center' }}>
      <div style={{ fontSize: 30, color: MUTED, marginBottom: 30, opacity: interpolate(f, [0, 20], [0, 1], { extrapolateRight: 'clamp' }) }}>
        Agora mesmo, em São Paulo, alguém procura no Google:
      </div>
      <SearchPill text={q.slice(0, chars)} cursor={typing} />
      <div style={{ marginTop: 72 }}>
        <Kinetic text="Vai encontrar a *sua oficina… ou a do concorrente?" start={170} step={3} size={56} maxWidth={860} align="center" accent={ORANGE} />
      </div>
    </Scene>
  );
};

// ============ 2. METHOD / keywords ============
const CHIPS = [
  { t: 'remap', c: ORANGE, x: -310, y: -150 },
  { t: 'stage 1', c: ORANGE, x: 0, y: -195 },
  { t: 'stage 2', c: ORANGE, x: 300, y: -145 },
  { t: 'pop and bang', c: ORANGE, x: -230, y: -40 },
  { t: 'downpipe', c: ORANGE, x: 240, y: -35 },
  { t: 'câmbio S tronic', c: BLUE, x: -300, y: 70 },
  { t: 'Mercedes C180', c: BLUE, x: 30, y: 65 },
  { t: 'BMW 320i', c: BLUE, x: 320, y: 85 },
  { t: 'Range Rover Evoque', c: BLUE, x: -170, y: 180 },
  { t: 'Audi A4', c: BLUE, x: 220, y: 185 },
];
const Method: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <Scene dur={dur} audio="b2.mp3">
      <Eyebrow>Passo 1 — Escutar o cliente</Eyebrow>
      <div style={{ marginTop: 18 }}>
        <Kinetic text="Descobrir *exatamente o que o dono de carro premium pesquisa." start={10} step={2.5} size={46} maxWidth={820} />
      </div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 300, bottom: 40, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ position: 'relative', width: 1, height: 1 }}>
          {CHIPS.map((c, i) => {
            const s = spring({ frame: f - (30 + i * 7), fps, config: { damping: 11, mass: 0.7 } });
            const fl = Math.sin((f + i * 20) / 30) * 6;
            return (
              <div
                key={i}
                style={{
                  position: 'absolute',
                  left: c.x,
                  top: c.y + fl,
                  transform: `translate(-50%,-50%) scale(${s})`,
                  opacity: Math.min(1, s),
                  background: 'rgba(16,28,40,0.9)',
                  border: `2px solid ${c.c}`,
                  color: c.c === ORANGE ? ORANGE2 : '#ffd2b3',
                  fontSize: 30,
                  fontWeight: 700,
                  padding: '14px 26px',
                  borderRadius: 40,
                  whiteSpace: 'nowrap',
                  boxShadow: `0 0 22px ${c.c}44`,
                }}
              >
                {c.t}
              </div>
            );
          })}
        </div>
      </div>
    </Scene>
  );
};

// ============ 3. PAGES + MAP ============
const Pages: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const cards = ['Remap Stage 1 e Stage 2', 'Mercedes C180: problemas comuns', 'Oficina BMW · Casa Verde'];
  const pin = spring({ frame: f - 60, fps, config: { damping: 9, mass: 0.6 } });
  const ripple = interpolate(f, [80, 130], [0, 150], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const rippleO = interpolate(f, [80, 130], [0.6, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <Scene dur={dur} audio="b3.mp3">
      <Eyebrow>Passo 2 — Construir o caminho</Eyebrow>
      <div style={{ marginTop: 16 }}>
        <Kinetic text="Uma *página certa pra cada busca — levando até a *oficina." start={8} step={2.2} size={42} maxWidth={860} />
      </div>
      <div style={{ position: 'absolute', left: 92, right: 92, top: 310, display: 'flex', gap: 46, alignItems: 'center' }}>
        {/* pages stack */}
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 16 }}>
          {cards.map((c, i) => {
            const s = spring({ frame: f - (20 + i * 12), fps, config: { damping: 200 } });
            return (
              <div
                key={i}
                style={{
                  opacity: s,
                  transform: `translateX(${(1 - s) * -60}px)`,
                  background: 'rgba(18,32,46,0.92)',
                  border: '1px solid rgba(120,160,190,0.25)',
                  borderRadius: 14,
                  padding: '18px 20px',
                  boxShadow: '0 10px 30px rgba(0,0,0,.35)',
                }}
              >
                <div style={{ display: 'flex', gap: 8, marginBottom: 12 }}>
                  <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#ff5f57' }} />
                  <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#febc2e' }} />
                  <div style={{ width: 12, height: 12, borderRadius: '50%', background: '#28c840' }} />
                </div>
                <div style={{ fontSize: 26, fontWeight: 700, color: WHITE }}>{c}</div>
                <div style={{ fontSize: 19, color: GREEN, marginTop: 4 }}>veloceautospecialista.com.br</div>
              </div>
            );
          })}
        </div>
        {/* map */}
        <div style={{ flex: 1, position: 'relative', height: 420, borderRadius: 20, overflow: 'hidden', background: 'linear-gradient(135deg,#13233250,#0c1a2850)', border: '1px solid rgba(120,160,190,0.25)' }}>
          <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: 0.4 }}>
            {[80, 170, 260, 350].map((y) => (
              <line key={'h' + y} x1="0" y1={y} x2="520" y2={y} stroke="#3a556b" strokeWidth="2" />
            ))}
            {[90, 200, 310, 420].map((x) => (
              <line key={'v' + x} x1={x} y1="0" x2={x} y2="420" stroke="#3a556b" strokeWidth="2" />
            ))}
          </svg>
          <div style={{ position: 'absolute', left: '50%', top: '48%', transform: 'translate(-50%,-50%)' }}>
            <div style={{ position: 'absolute', left: '50%', top: '100%', transform: 'translate(-50%,-50%)', width: ripple, height: ripple * 0.4, borderRadius: '50%', border: `3px solid ${ORANGE}`, opacity: rippleO }} />
            <div style={{ transform: `translateY(${(1 - pin) * -180}px) scale(${0.6 + pin * 0.4})` }}>
              <svg width="72" height="90" viewBox="0 0 24 30">
                <path d="M12 0 C5 0 0 5 0 12 C0 21 12 30 12 30 C12 30 24 21 24 12 C24 5 19 0 12 0 Z" fill={ORANGE} />
                <circle cx="12" cy="12" r="5" fill="#0c0c0d" />
              </svg>
            </div>
          </div>
          <div style={{ position: 'absolute', bottom: 16, left: 0, right: 0, textAlign: 'center', fontSize: 26, fontWeight: 700, color: WHITE, opacity: pin }}>📍 Casa Verde · Zona Norte</div>
        </div>
      </div>
    </Scene>
  );
};

// ============ 4. RANKING (palavras que subiram) ============
// Search Console: posição média 19/10–15/11 vs 24/11–21/12.
const MOVERS = [
  { q: 'remap carro', from: 10.8, to: 7.0 },
  { q: 'stage 1', from: 9.5, to: 6.5 },
  { q: 'quanto custa um remap', from: 11.3, to: 9.2 },
  { q: 'stage 2 o que é', from: 9.1, to: 7.3 },
];
const fmt1 = (n: number) => n.toFixed(1).replace('.', ',');
const Fonte: React.FC<{ t: string }> = ({ t }) => (
  <div style={{ position: 'absolute', right: 92, top: 44, fontSize: 19, color: GREY, letterSpacing: 1 }}>{t}</div>
);
const Serp: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const badge = spring({ frame: f - 300, fps, config: { damping: 11, mass: 0.8 } });
  return (
    <Scene dur={dur} audio="b4.mp3">
      <Eyebrow>Passo 3 — Subir no Google</Eyebrow>
      <Fonte t="Search Console · posição média" />
      <div style={{ marginTop: 14, marginBottom: 26 }}>
        <Kinetic text="Posição por posição, rumo ao *topo da página." start={8} step={2.2} size={40} maxWidth={820} />
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
        {MOVERS.map((m, i) => {
          const st = 26 + i * 16;
          const s = spring({ frame: f - st, fps, config: { damping: 200 } });
          const pos = interpolate(f, [st + 14, st + 60], [m.from, m.to], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
          const done = f > st + 60;
          return (
            <div key={i} style={{ opacity: s, transform: `translateX(${(1 - s) * -50}px)`, display: 'flex', alignItems: 'center', gap: 22, background: 'rgba(30,28,27,0.88)', border: `1px solid ${done ? ORANGE : 'rgba(255,255,255,0.12)'}`, borderRadius: 16, padding: '18px 26px' }}>
              <div style={{ flex: 1, fontSize: 34, fontWeight: 700, color: WHITE }}>“{m.q}”</div>
              <div style={{ fontSize: 28, color: GREY, fontVariantNumeric: 'tabular-nums' }}>{fmt1(m.from)}º</div>
              <div style={{ fontSize: 30, color: ORANGE }}>→</div>
              <div style={{ minWidth: 120, textAlign: 'right', fontSize: 44, fontWeight: 800, color: done ? ORANGE : WHITE, fontVariantNumeric: 'tabular-nums' }}>{fmt1(pos)}º</div>
            </div>
          );
        })}
      </div>
      <div style={{ marginTop: 30, display: 'flex', alignItems: 'center', gap: 22, transform: `scale(${badge})`, transformOrigin: 'left center', opacity: Math.min(1, badge) }}>
        <div style={{ background: `linear-gradient(135deg,${ORANGE2},${ORANGE})`, color: '#0c0c0d', fontWeight: 800, fontSize: 40, padding: '12px 26px', borderRadius: 16 }}>12 buscas no top 3</div>
        <div style={{ fontSize: 24, color: MUTED, lineHeight: 1.3 }}>“câmbio S tronic” em 2º<br /><span style={{ color: GREY, fontSize: 20 }}>buscas com 10+ aparições · 24/11 a 21/12</span></div>
      </div>
    </Scene>
  );
};

// ============ 5. VISIBILIDADE (bars) ============
// ============ LEGENDA (para cenas sem narração) ============
const Caption: React.FC<{ phrases: string[]; dur: number }> = ({ phrases, dur }) => {
  const f = useCurrentFrame();
  const n = phrases.length;
  const seg = dur / n;
  const idx = Math.min(n - 1, Math.floor(f / seg));
  const local = f - idx * seg;
  const appear = interpolate(local, [0, 10], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const out = interpolate(local, [seg - 10, seg], [1, idx < n - 1 ? 0 : 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const op = Math.min(appear, out);
  return (
    <div style={{ position: 'absolute', left: 48, right: 48, bottom: 30, display: 'flex', justifyContent: 'center', zIndex: 26, pointerEvents: 'none' }}>
      <div
        style={{
          opacity: op,
          transform: `translateY(${(1 - appear) * 10}px)`,
          background: 'rgba(6,12,20,0.82)',
          border: `1px solid ${ORANGE}59`,
          borderRadius: 14,
          padding: '14px 26px',
          maxWidth: 900,
          textAlign: 'center',
          boxShadow: '0 10px 30px rgba(0,0,0,.4)',
        }}
      >
        <span style={{ fontSize: 30, lineHeight: 1.3, color: WHITE, fontWeight: 600 }}>{phrases[idx]}</span>
      </div>
    </div>
  );
};

const Visibilidade: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const count = useCount(27210, 3206, 12, 120);
  const maxH = 400;
  const maxV = Math.max(...IMPRESSIONS);
  const badge = spring({ frame: f - 320, fps, config: { damping: 11, mass: 0.8 } });
  return (
    <Scene dur={dur} audio="b5.mp3">
      <Eyebrow>O resultado — Visibilidade</Eyebrow>
      <Fonte t="Google Search Console" />
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 18, marginTop: 10 }}>
        <div style={{ fontSize: 96, fontWeight: 800, fontVariantNumeric: 'tabular-nums', color: ORANGE, textShadow: `0 0 40px ${ORANGE}55` }}>{fmt(count)}</div>
        <div style={{ fontSize: 32, color: MUTED }}>aparições no Google / semana</div>
      </div>
      <div style={{ fontSize: 28, marginTop: -2 }}>
        de <b>3.206</b> (semana de 19/10) para <b>27.210</b> (semana de 14/12)
      </div>
      <div style={{ display: 'flex', alignItems: 'flex-end', gap: 18, height: maxH, marginTop: 40, position: 'relative' }}>
        {IMPRESSIONS.map((v, i) => {
          const grow = spring({ frame: f - (16 + i * 6), fps, config: { damping: 200 } });
          const h = (v / maxV) * maxH * grow;
          const peak = i >= 7;
          return (
            <div key={i} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
              <div
                style={{
                  width: '100%',
                  height: Math.max(h, 2),
                  background: peak ? `linear-gradient(180deg,${ORANGE2},${ORANGE})` : '#365169',
                  borderRadius: '6px 6px 0 0',
                  boxShadow: peak ? `0 0 24px ${ORANGE}66` : 'none',
                }}
              />
              <div style={{ fontSize: 21, color: MUTED }}>{WEEKS[i]}</div>
            </div>
          );
        })}
        <div
          style={{
            position: 'absolute',
            right: -6,
            top: -14,
            transform: `scale(${badge}) rotate(${(1 - badge) * -12}deg)`,
            background: `linear-gradient(135deg,${ORANGE2},${ORANGE})`,
            color: '#0c0c0d',
            fontWeight: 800,
            fontSize: 48,
            padding: '10px 28px',
            borderRadius: 16,
            boxShadow: '0 12px 36px rgba(0,0,0,.45)',
          }}
        >
          8,5x 🚀
        </div>
      </div>
      <Caption dur={dur} phrases={['Na 1ª semana medida: 3.206 aparições no Google.', 'Na última semana: 27.210. Oito vezes e meia mais.']} />
    </Scene>
  );
};

// ============ 6. TRÁFEGO (line) ============
const Trafego: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const count = useCount(146, 18, 12, 95);
  const W = 880;
  const H = 360;
  const maxV = Math.max(...CLICKS);
  const pts = CLICKS.map((v, i) => [(i / (CLICKS.length - 1)) * W, H - (v / maxV) * H] as const);
  const d = pts.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
  const area = `${d} L ${W} ${H} L 0 ${H} Z`;
  const draw = interpolate(f, [15, 100], [1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const headI = Math.min(CLICKS.length - 1, Math.floor(interpolate(f, [15, 100], [0, CLICKS.length - 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })));
  const head = pts[headI];
  return (
    <Scene dur={dur} audio="b6.mp3">
      <Eyebrow>O resultado — Tráfego</Eyebrow>
      <Fonte t="Google Search Console" />
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 18, marginTop: 10 }}>
        <div style={{ fontSize: 96, fontWeight: 800, fontVariantNumeric: 'tabular-nums', color: ORANGE, textShadow: `0 0 40px ${ORANGE}55` }}>{fmt(count)}</div>
        <div style={{ fontSize: 32, color: MUTED }}>cliques do Google / semana</div>
      </div>
      <div style={{ fontSize: 28, marginTop: -2 }}>
        de <b>18</b> para <b>146</b> — <span style={{ color: ORANGE2 }}>8x mais, sem pagar por clique</span>
      </div>
      <svg width={W} height={H + 40} style={{ marginTop: 42, overflow: 'visible', alignSelf: 'center' }}>
        <defs>
          <linearGradient id="fill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor={ORANGE} stopOpacity="0.35" />
            <stop offset="100%" stopColor={ORANGE} stopOpacity="0" />
          </linearGradient>
        </defs>
        <path d={area} fill="url(#fill)" opacity={interpolate(f, [60, 100], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })} />
        <path d={d} fill="none" stroke={ORANGE} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={draw} style={{ filter: `drop-shadow(0 0 10px ${ORANGE}88)` }} />
        {head && draw > 0.02 && <circle cx={head[0]} cy={head[1]} r={11} fill={WHITE} style={{ filter: `drop-shadow(0 0 12px ${ORANGE})` }} />}
        {pts.map((p, i) => {
          const show = interpolate(f, [15 + i * 6, 24 + i * 6], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
          return <circle key={i} cx={p[0]} cy={p[1]} r={6 * show} fill={WHITE} />;
        })}
      </svg>
      <Caption dur={dur} phrases={['Mais gente vendo é mais gente clicando.', 'De 18 para 146 cliques do Google por semana.']} />
    </Scene>
  );
};

// ============ 7. CONVERSÃO (funnel + whatsapp) ============
const Conversao: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const stages = [
    { label: 'Aparições no Google', val: '90.866', w: 100, c: '#4a4541' },
    { label: 'Pessoas no site', val: '442', w: 72, c: ORANGE2 },
    { label: 'Contatos no WhatsApp', val: '66', w: 52, c: ORANGE },
  ];
  const wa = spring({ frame: f - 255, fps, config: { damping: 11, mass: 0.7 } });
  return (
    <Scene dur={dur} audio="b7.mp3">
      <Eyebrow>O resultado — Conversão</Eyebrow>
      <Fonte t="Search Console + GA4 · 18/10 a 21/12" />
      <div style={{ marginTop: 14 }}>
        <Kinetic text="Visita vira conversa. Conversa vira *cliente." start={8} step={2.4} size={40} maxWidth={820} />
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14, marginTop: 34 }}>
        {stages.map((s, i) => {
          const grow = spring({ frame: f - (16 + i * 18), fps, config: { damping: 200 } });
          return (
            <React.Fragment key={i}>
              <div
                style={{
                  width: `${s.w * grow}%`,
                  background: i === 0 ? s.c : `linear-gradient(135deg,${ORANGE2},${s.c})`,
                  color: i === 0 ? WHITE : '#0c0c0d',
                  borderRadius: 14,
                  padding: '20px 30px',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  gap: 18,
                  opacity: grow,
                  boxShadow: i === 2 ? `0 0 30px ${ORANGE}55` : 'none',
                }}
              >
                <span style={{ fontSize: 27, fontWeight: 700, minWidth: 0 }}>{s.label}</span>
                <span style={{ fontSize: 42, fontWeight: 800, fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap' }}>{s.val}</span>
              </div>
              {i < stages.length - 1 && <div style={{ fontSize: 28, color: GREY, opacity: grow }}>▼</div>}
            </React.Fragment>
          );
        })}
      </div>
      {/* whatsapp notification */}
      <div
        style={{
          position: 'absolute',
          right: 92,
          bottom: 170,
          transform: `scale(${wa}) translateY(${(1 - wa) * 30}px)`,
          opacity: wa,
          background: '#0b3d2e',
          border: `2px solid ${GREEN}`,
          borderRadius: 18,
          padding: '18px 24px',
          display: 'flex',
          alignItems: 'center',
          gap: 16,
          boxShadow: `0 10px 40px ${GREEN}44`,
        }}
      >
        <div style={{ fontSize: 40 }}>💬</div>
        <div>
          <div style={{ fontSize: 28, fontWeight: 800, color: WHITE }}>+66 contatos</div>
          <div style={{ fontSize: 22, color: GREEN }}>pelo site · 36 só no último mês ✓</div>
        </div>
      </div>
      <Caption dur={dur} phrases={['Desde outubro: 90.866 aparições e 442 pessoas no site.', '66 pessoas chamaram no WhatsApp — 36 só nas últimas 4 semanas.']} />
    </Scene>
  );
};

// ============ 8. DOR ============
const Dor: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const walk = interpolate(f, [60, 160], [0, 76], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const pulse = 0.5 + 0.5 * Math.sin(f / 8);
  // was a fast opacity strobe on "não aparece" (~5x/s) — read as flickering title; now a single fade-in, steady red
  const flick = interpolate(f, [8, 26], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <Scene dur={dur} audio="b8.mp3" tint="rgba(60,20,24,0.55)" style={{ justifyContent: 'center' }}>
      <Eyebrow color={RED}>Agora pense no contrário</Eyebrow>
      <div style={{ fontSize: 56, fontWeight: 800, lineHeight: 1.14, maxWidth: 880, marginTop: 16 }}>
        <Rise delay={8}>Oficina que</Rise>{' '}
        <span style={{ color: RED, opacity: flick }}>não aparece</span>{' '}
        <Rise delay={20}>no Google</Rise>{' '}
        <Rise delay={30}>simplesmente</Rise>{' '}
        <span style={{ color: RED }}>não existe</span>{' '}
        <Rise delay={42}>pro cliente.</Rise>
      </div>
      <div style={{ marginTop: 70, display: 'flex', alignItems: 'center', gap: 20, fontSize: 40 }}>
        <div style={{ width: 300, color: GREY, fontSize: 28, border: `2px dashed ${GREY}`, borderRadius: 12, padding: '16px 18px', textAlign: 'center' }}>
          Sua oficina<br />(invisível)
        </div>
        <div style={{ flex: 1, position: 'relative', height: 60, minWidth: 0 }}>
          <div style={{ position: 'absolute', top: 28, left: 0, right: 0, borderTop: `2px dashed ${GREY}` }} />
          <div style={{ position: 'absolute', right: 6, top: 8, fontSize: 34 }}>➡️</div>
          <div style={{ position: 'absolute', left: `${walk}%`, top: 2, fontSize: 46 }}>🚶</div>
        </div>
        <div
          style={{
            width: 300,
            background: RED,
            color: WHITE,
            fontWeight: 800,
            fontSize: 30,
            borderRadius: 12,
            padding: '20px 18px',
            textAlign: 'center',
            boxShadow: `0 0 ${20 + pulse * 28}px rgba(255,91,77,${0.4 + pulse * 0.3})`,
          }}
        >
          CONCORRENTE
        </div>
      </div>
      <div style={{ marginTop: 56, fontSize: 36, fontWeight: 700, opacity: interpolate(f, [190, 220], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) }}>
        Cada busca perdida é um <span style={{ color: RED }}>carro indo pro concorrente.</span>
      </div>
    </Scene>
  );
};

// ============ 9. CTA ============
const Cta: React.FC<{ dur: number }> = ({ dur }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const slide = (de: number) => ({
    opacity: interpolate(f, [de, de + 18], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }),
    transform: `translateY(${interpolate(f, [de, de + 18], [26, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' })}px)`,
  });
  const pulse = 1 + 0.03 * Math.sin(f / 9);
  const pop = spring({ frame: f - 180, fps, config: { damping: 10, mass: 0.7 } });
  return (
    <Scene dur={dur} audio="b9.mp3" style={{ justifyContent: 'center', alignItems: 'flex-start' }}>
      <Kinetic text="Em *8 semanas: de 18 para *146 cliques por semana." start={6} step={3} size={54} maxWidth={880} />
      <div style={{ fontSize: 38, color: MUTED, marginTop: 20, ...slide(42) }}>
        Encontrada todos os dias. <b style={{ color: GREEN }}>Sem pagar por clique.</b>
      </div>
      <div style={{ marginTop: 44, fontSize: 60, fontWeight: 800, color: ORANGE, transform: `scale(${pop})`, transformOrigin: 'left center', opacity: pop }}>
        A sua empresa também pode. E aí?
      </div>
      <div style={{ marginTop: 50, display: 'flex', alignItems: 'center', gap: 26, flexWrap: 'wrap', ...slide(225) }}>
        <Img src={staticFile('seoamplify.png')} style={{ height: 58, width: 'auto' }} />
        <div style={{ background: GREEN, color: '#05271b', fontWeight: 800, fontSize: 30, padding: '16px 28px', borderRadius: 50, transform: `scale(${pulse})`, boxShadow: `0 0 30px ${GREEN}55` }}>
          💬 (11) 94261-9795
        </div>
      </div>
    </Scene>
  );
};

// ============ main ============
const Progress: React.FC = () => {
  const f = useCurrentFrame();
  const w = interpolate(f, [0, TOTAL], [0, 100], { extrapolateRight: 'clamp' });
  return <div style={{ position: 'absolute', left: 0, bottom: 0, height: 7, width: `${w}%`, background: ORANGE, boxShadow: `0 0 16px ${ORANGE}`, zIndex: 30 }} />;
};

export const CaseVideo: React.FC = () => {
  return (
    <AbsoluteFill style={{ background: `radial-gradient(130% 130% at 70% 10%, ${NAVY2} 0%, ${NAVY1} 72%)`, fontFamily: FONT, color: WHITE }}>
      <AnimatedBg />
      <Series>
        <Series.Sequence durationInFrames={DURATIONS[0]}><Intro dur={DURATIONS[0]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[1]}><Hook dur={DURATIONS[1]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[2]}><Method dur={DURATIONS[2]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[3]}><Pages dur={DURATIONS[3]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[4]}><Serp dur={DURATIONS[4]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[5]}><Visibilidade dur={DURATIONS[5]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[6]}><Trafego dur={DURATIONS[6]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[7]}><Conversao dur={DURATIONS[7]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[8]}><Dor dur={DURATIONS[8]} /></Series.Sequence>
        <Series.Sequence durationInFrames={DURATIONS[9]}><Cta dur={DURATIONS[9]} /></Series.Sequence>
      </Series>
      <Vignette />
      <Progress />
    </AbsoluteFill>
  );
};

// ============ Stories 9:16 (1080x1920) ============
export const CaseVideoStories: React.FC = () => {
  return (
    <AbsoluteFill style={{ background: NAVY1, fontFamily: FONT, color: WHITE }}>
      <AnimatedBg />
      {/* top brand band */}
      <div style={{ position: 'absolute', top: 0, left: 0, right: 0, height: 420, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 20 }}>
        <Img src={staticFile('veloce.png')} style={{ height: 120, width: 'auto' }} />
        <div style={{ fontSize: 30, letterSpacing: 6, color: MUTED, textTransform: 'uppercase' }}>resultados no Google</div>
      </div>
      {/* square content centered */}
      <div style={{ position: 'absolute', top: 420, left: 0, width: 1080, height: 1080, overflow: 'hidden', boxShadow: '0 0 60px rgba(0,0,0,.55)' }}>
        <CaseVideo />
      </div>
      {/* bottom CTA band */}
      <div style={{ position: 'absolute', bottom: 0, left: 0, right: 0, height: 420, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 22, padding: '0 60px', textAlign: 'center' }}>
        <div style={{ fontSize: 44, fontWeight: 800, color: WHITE }}>Quer um resultado assim?</div>
        <div style={{ background: GREEN, color: '#05271b', fontWeight: 800, fontSize: 38, padding: '20px 40px', borderRadius: 60, boxShadow: `0 0 36px ${GREEN}55` }}>💬 (11) 94261-9795</div>
        <div style={{ fontSize: 28, color: MUTED }}>SEO Amplify</div>
      </div>
    </AbsoluteFill>
  );
};
