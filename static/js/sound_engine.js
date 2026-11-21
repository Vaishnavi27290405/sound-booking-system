/**
 * Chintamani Sound - Dolby Acoustics & Web Audio Test Engine
 * Real-time synthesis, Sub-Bass generator, 8D spatializer & Audio Spectrum Visualizer
 */

class DolbySoundEngine {
  constructor() {
    this.audioCtx = null;
    this.analyser = null;
    this.masterGain = null;
    this.isPlaying = false;
    this.currentMode = null;
    this.animationFrameId = null;
    this.orbitInterval = null;
    this.rhythmInterval = null;
    this.activeNodes = [];
    this.canvas = null;
    this.canvasCtx = null;
  }

  init() {
    if (!this.audioCtx) {
      const AudioContext = window.AudioContext || window.webkitAudioContext;
      this.audioCtx = new AudioContext();

      this.analyser = this.audioCtx.createAnalyser();
      this.analyser.fftSize = 128;

      this.masterGain = this.audioCtx.createGain();
      this.masterGain.gain.setValueAtTime(0.7, this.audioCtx.currentTime);

      this.masterGain.connect(this.analyser);
      this.analyser.connect(this.audioCtx.destination);

      this.canvas = document.getElementById('audioVisualizerCanvas');
      if (this.canvas) {
        this.canvasCtx = this.canvas.getContext('2d');
        this.drawVisualizer();
      }
    }

    if (this.audioCtx.state === 'suspended') {
      this.audioCtx.resume();
    }
  }

  setVolume(val) {
    if (this.masterGain && this.audioCtx) {
      this.masterGain.gain.setValueAtTime(val, this.audioCtx.currentTime);
    }
  }

  stop() {
    this.isPlaying = false;
    this.currentMode = null;
    if (this.orbitInterval) {
      clearInterval(this.orbitInterval);
      this.orbitInterval = null;
    }
    if (this.rhythmInterval) {
      clearInterval(this.rhythmInterval);
      this.rhythmInterval = null;
    }

    this.activeNodes.forEach(node => {
      try {
        if (node.stop) node.stop();
        if (node.disconnect) node.disconnect();
      } catch (e) {}
    });
    this.activeNodes = [];

    const speaker = document.getElementById('speakerCone');
    if (speaker) speaker.classList.remove('speaker-vibrating');

    const statusBadge = document.getElementById('soundStatusBadge');
    if (statusBadge) {
      statusBadge.textContent = 'STANDBY • READY TO TEST';
      statusBadge.className = 'badge bg-secondary';
    }

    // Reset preset buttons active state
    document.querySelectorAll('.preset-btn-card').forEach(btn => btn.classList.remove('active'));
  }

  // 1. SUB-BASS RUMBLE TEST (35Hz - 60Hz)
  playSubBass() {
    this.init();
    this.stop();
    this.isPlaying = true;
    this.currentMode = 'sub_bass';

    const now = this.audioCtx.currentTime;

    // Sub sine oscillator
    const osc = this.audioCtx.createOscillator();
    const subGain = this.audioCtx.createGain();

    osc.type = 'sine';
    // Frequency sweep from 45Hz down to 32Hz, then pulsing at 40Hz
    osc.frequency.setValueAtTime(50, now);
    osc.frequency.exponentialRampToValueAtTime(36, now + 1.5);
    osc.frequency.exponentialRampToValueAtTime(45, now + 3.0);

    // Subtle harmonic warmth
    const distortion = this.audioCtx.createWaveShaper();
    distortion.curve = this.makeDistortionCurve(10);

    // Low pass filter
    const filter = this.audioCtx.createBiquadFilter();
    filter.type = 'lowpass';
    filter.frequency.setValueAtTime(90, now);

    // Pulsing gain
    subGain.gain.setValueAtTime(0.01, now);
    subGain.gain.linearRampToValueAtTime(0.85, now + 0.3);

    osc.connect(filter);
    filter.connect(distortion);
    distortion.connect(subGain);
    subGain.connect(this.masterGain);

    osc.start(now);
    this.activeNodes.push(osc, subGain, filter, distortion);

    const speaker = document.getElementById('speakerCone');
    if (speaker) speaker.classList.add('speaker-vibrating');

    this.updateStatus('ACTIVE • 38Hz SUB-BASS HORN RUMBLE', 'badge bg-primary text-white');
  }

  // 2. DOLBY 8D SPATIAL SURROUND PANNING
  playDolby8D() {
    this.init();
    this.stop();
    this.isPlaying = true;
    this.currentMode = 'dolby_8d';

    const panner = this.audioCtx.createStereoPanner ? this.audioCtx.createStereoPanner() : null;

    let panPos = -1.0;
    let panDir = 0.05;

    // Pulse a rhythmic beat
    const beatFunc = () => {
      if (!this.isPlaying || this.currentMode !== 'dolby_8d') return;
      const t = this.audioCtx.currentTime;

      // Kick / punch
      const osc = this.audioCtx.createOscillator();
      const gain = this.audioCtx.createGain();

      osc.type = 'sine';
      osc.frequency.setValueAtTime(120, t);
      osc.frequency.exponentialRampToValueAtTime(42, t + 0.25);

      gain.gain.setValueAtTime(0.9, t);
      gain.gain.exponentialRampToValueAtTime(0.001, t + 0.28);

      if (panner) {
        panner.pan.setValueAtTime(panPos, t);
        osc.connect(gain);
        gain.connect(panner);
        panner.connect(this.masterGain);
      } else {
        osc.connect(gain);
        gain.connect(this.masterGain);
      }

      osc.start(t);
      osc.stop(t + 0.3);

      // Rotate stereo panning position 360 degrees
      panPos += panDir;
      if (panPos >= 1.0) { panPos = 1.0; panDir = -0.08; }
      if (panPos <= -1.0) { panPos = -1.0; panDir = 0.08; }
    };

    beatFunc();
    this.rhythmInterval = setInterval(beatFunc, 220);

    const speaker = document.getElementById('speakerCone');
    if (speaker) speaker.classList.add('speaker-vibrating');

    this.updateStatus('ACTIVE • 8D DOLBY 360° SPATIAL ROTATION', 'badge bg-info text-dark');
  }

  // 3. LINE ARRAY FREQUENCY SWEEP (Vocal & Treble Clarity)
  playClaritySweep() {
    this.init();
    this.stop();
    this.isPlaying = true;
    this.currentMode = 'clarity';

    const now = this.audioCtx.currentTime;
    const osc = this.audioCtx.createOscillator();
    const gain = this.audioCtx.createGain();

    osc.type = 'triangle';
    osc.frequency.setValueAtTime(250, now);
    osc.frequency.exponentialRampToValueAtTime(12000, now + 4.5);
    osc.frequency.exponentialRampToValueAtTime(1000, now + 7.0);

    gain.gain.setValueAtTime(0.01, now);
    gain.gain.linearRampToValueAtTime(0.4, now + 0.2);
    gain.gain.setValueAtTime(0.4, now + 6.8);
    gain.gain.linearRampToValueAtTime(0.01, now + 7.5);

    osc.connect(gain);
    gain.connect(this.masterGain);

    osc.start(now);
    osc.stop(now + 7.5);

    this.activeNodes.push(osc, gain);

    osc.onended = () => {
      this.stop();
    };

    this.updateStatus('ACTIVE • LLOYD LEE LINE ARRAY HIGH CLARITY SWEEP', 'badge bg-success text-white');
  }

  // 4. FESTIVAL DHOL-TASHA & DOLBY BEAT DROP
  playFestivalBeat() {
    this.init();
    this.stop();
    this.isPlaying = true;
    this.currentMode = 'festival';

    const bpm = 138;
    const interval = (60 / bpm) * 500; // 16th beat sync

    let step = 0;
    const pattern = [1, 0, 2, 0, 1, 1, 2, 1, 1, 0, 2, 0, 1, 2, 1, 2];

    const playStep = () => {
      if (!this.isPlaying || this.currentMode !== 'festival') return;
      const t = this.audioCtx.currentTime;
      const hit = pattern[step % pattern.length];

      if (hit === 1) {
        // Deep Dhol Bass Thump (42Hz)
        const osc = this.audioCtx.createOscillator();
        const gain = this.audioCtx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(95, t);
        osc.frequency.exponentialRampToValueAtTime(38, t + 0.35);

        gain.gain.setValueAtTime(0.95, t);
        gain.gain.exponentialRampToValueAtTime(0.001, t + 0.38);

        osc.connect(gain);
        gain.connect(this.masterGain);
        osc.start(t);
        osc.stop(t + 0.4);

        const speaker = document.getElementById('speakerCone');
        if (speaker) {
          speaker.classList.add('speaker-vibrating');
          setTimeout(() => speaker.classList.remove('speaker-vibrating'), 150);
        }
      } else if (hit === 2) {
        // High Snappy Tasha Accent
        const osc = this.audioCtx.createOscillator();
        const gain = this.audioCtx.createGain();
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(520, t);
        osc.frequency.exponentialRampToValueAtTime(140, t + 0.08);

        gain.gain.setValueAtTime(0.4, t);
        gain.gain.exponentialRampToValueAtTime(0.01, t + 0.1);

        osc.connect(gain);
        gain.connect(this.masterGain);
        osc.start(t);
        osc.stop(t + 0.12);
      }

      step++;
    };

    playStep();
    this.rhythmInterval = setInterval(playStep, interval);

    this.updateStatus('ACTIVE • FESTIVAL DHOL-TASHA DOLBY DROP (138 BPM)', 'badge bg-warning text-dark');
  }

  updateStatus(text, badgeClass) {
    const statusBadge = document.getElementById('soundStatusBadge');
    if (statusBadge) {
      statusBadge.textContent = text;
      statusBadge.className = badgeClass;
    }
  }

  makeDistortionCurve(amount) {
    const k = typeof amount === 'number' ? amount : 50;
    const n_samples = 44100;
    const curve = new Float32Array(n_samples);
    const deg = Math.PI / 180;
    for (let i = 0; i < n_samples; ++i) {
      const x = (i * 2) / n_samples - 1;
      curve[i] = ((3 + k) * x * 20 * deg) / (Math.PI + k * Math.abs(x));
    }
    return curve;
  }

  drawVisualizer() {
    if (!this.canvasCtx || !this.analyser) return;

    this.animationFrameId = requestAnimationFrame(() => this.drawVisualizer());

    const bufferLength = this.analyser.frequencyBinCount;
    const dataArray = new Uint8Array(bufferLength);
    this.analyser.getByteFrequencyData(dataArray);

    const width = this.canvas.width;
    const height = this.canvas.height;

    this.canvasCtx.clearRect(0, 0, width, height);

    const barWidth = (width / bufferLength) * 2.2;
    let barHeight;
    let x = 0;

    for (let i = 0; i < bufferLength; i++) {
      barHeight = (dataArray[i] / 255) * height;

      // Gradient color from neon violet to cyan
      const grad = this.canvasCtx.createLinearGradient(0, height, 0, 0);
      grad.addColorStop(0, 'rgba(147, 51, 234, 0.8)');
      grad.addColorStop(0.5, 'rgba(192, 38, 211, 0.9)');
      grad.addColorStop(1, 'rgba(6, 182, 212, 1)');

      this.canvasCtx.fillStyle = grad;
      this.canvasCtx.fillRect(x, height - barHeight, barWidth - 2, barHeight);

      x += barWidth;
    }
  }
}

// Global instance
const dolbyEngine = new DolbySoundEngine();

function triggerSoundPreset(mode, element) {
  document.querySelectorAll('.preset-btn-card').forEach(b => b.classList.remove('active'));
  if (element) element.classList.add('active');

  if (mode === 'sub_bass') {
    dolbyEngine.playSubBass();
  } else if (mode === 'dolby_8d') {
    dolbyEngine.playDolby8D();
  } else if (mode === 'clarity') {
    dolbyEngine.playClaritySweep();
  } else if (mode === 'festival') {
    dolbyEngine.playFestivalBeat();
  }
}

function stopSoundTest() {
  dolbyEngine.stop();
}
