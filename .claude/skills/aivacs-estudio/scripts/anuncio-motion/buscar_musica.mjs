import { searchSounds, heygenAuthHeaders, downloadTo } from '/home/user/es.aivacs/.claude/skills/media-use/audio/scripts/lib/heygen.mjs';
const out = process.argv[2];
const Q = {
  t1: 'upbeat festive winter pop commercial, bright, sleigh bells, happy',
  t2: 'warm reassuring acoustic corporate, gentle piano and guitar, trustworthy',
  t3: 'energetic modern pop beat commercial, confident, claps, positive',
};
const h = await heygenAuthHeaders();
for (const [k, q] of Object.entries(Q)) {
  const r = await searchSounds(q, 'music', h, { limit: 4 });
  for (const [i, s] of r.entries()) {
    console.log(k, i, (s.score ?? 0).toFixed(2), s.duration, s.name, '|', (s.description || '').slice(0, 90));
    await downloadTo(s.audio_url, `${out}/${k}-${i}.mp3`);
  }
}
