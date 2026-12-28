const pick = document.querySelector('#pick');
const questions = [...document.querySelectorAll('#questions li')];
pick.hidden = false;
pick.onclick = () => {
  const options = questions.filter(item => !item.classList.contains('active'));
  const selected = options[Math.floor(Math.random() * options.length)];
  questions.forEach(item => item.classList.toggle('active', item === selected));
  selected.tabIndex = -1;
  selected.focus({preventScroll:true});
  selected.scrollIntoView({block:'center'});
};

const beat = document.querySelector('#beat');
let audio;
beat.hidden = !window.AudioContext;
function stopBeat() {
  audio?.close();
  audio = null;
  beat.setAttribute('aria-pressed','false');
  beat.querySelector('span').textContent = 'Play a beat';
}

beat.onclick = () => {
  if (audio) return stopBeat();
  audio = new AudioContext();
  beat.setAttribute('aria-pressed','true');
  beat.querySelector('span').textContent = 'Stop beat';
  // Eight bars at 100 BPM, scheduled on the audio clock.
  function hit(time, frequency, end, volume, duration, type = 'sine') {
    const tone = audio.createOscillator();
    const gain = audio.createGain();
    tone.type = type;
    tone.frequency.setValueAtTime(frequency,time);
    tone.frequency.exponentialRampToValueAtTime(end,time + duration * .4);
    gain.gain.setValueAtTime(0,time);
    gain.gain.linearRampToValueAtTime(volume,time + .003);
    gain.gain.exponentialRampToValueAtTime(.0001,time + duration);
    tone.connect(gain).connect(audio.destination);
    tone.start(time);
    tone.stop(time + duration);
    return tone;
  }
  const start = audio.currentTime + .05;
  for (let i = 0; i < 128; i++) {
    const t = start + i * .15;
    if ([0,6,8,11].includes(i % 16)) hit(t,165,48,.48,.34);
    if (i % 8 === 4) hit(t,350,145,.17,.19,'triangle');
    if (i % 2 === 0) hit(t,7200,4200,.028,.065,'square');
    if ([3,7,10,14].includes(i % 16)) {
      const note = [220,330,294,262][Math.floor(i / 16) % 4];
      hit(t,note,note,.12,.29,'triangle');
    }
  }
  const current = audio;
  hit(start + 19.2,165,48,.45,.4).onended = () => {
    if (audio === current) stopBeat();
  };
};
window.addEventListener('pagehide',stopBeat);
