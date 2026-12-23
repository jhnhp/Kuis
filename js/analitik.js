/* Statistik pengunjung lewat Google Analytics 4. Dimuat di semua halaman Learn dan di Kuis/.
   Berkas yang sama ada di repo Kuis yang terpisah (js/analitik.js). Kalau diubah, ubah keduanya, termasuk ID_GA.

   Isi ID_GA dengan Measurement ID (G-XXXXXXXXXX) dari Google Analytics: Admin › Data streams › Web.
   Selama masih kosong, tidak ada yang dimuat dan tidak ada yang dikirim.

   Tidak pernah dikirim: nama siswa, isi pencarian, dan jawaban tiap soal. Kalau menambah kejadian baru,
   sesuaikan juga penjelasannya di privasi.html. Di komputer sendiri (localhost) statistik mati;
   tambahkan ?uji-analitik di alamat untuk mencobanya. */

(() => {
  const ID_GA = 'G-ZKY0LVMDFY';

  const KUNCI = 'nalarin:tanpa-statistik';
  const ditolak = () => { try{ return localStorage.getItem(KUNCI) === '1'; }catch(e){ return false; } };
  const P = new URLSearchParams(location.search);
  const sendiri = /^(localhost|127\.0\.0\.1|\[::1\]|)$/.test(location.hostname) && !P.has('uji-analitik');
  const penerus = 'jadi' in document.documentElement.dataset && /\/bab\.html$/.test(location.pathname);   // hanya meneruskan ke halaman jadi
  const aktif = /^G-[A-Z0-9]+$/.test(ID_GA) && !sendiri && !penerus && !ditolak();

  window.dataLayer = window.dataLayer || [];
  function gtag(){ dataLayer.push(arguments); }
  let jalan = false; const antre = [];     // kejadian sebelum Google Analytics dimulai

  // dipakai js/pelajaran.js dan Kuis/js/kuis.js: Analitik.catat('kuis_mulai', {kuis: '…'})
  window.Analitik = {
    catat(nama, isi){
      if(!aktif || ditolak()) return;
      if(jalan) gtag('event', nama, isi || {}); else antre.push([nama, isi || {}]);
    },
    ditolak,
    atur(boleh){
      try{ boleh ? localStorage.removeItem(KUNCI) : localStorage.setItem(KUNCI, '1'); }catch(e){}
      if(ID_GA) window['ga-disable-' + ID_GA] = !boleh;
      if(!boleh) document.cookie.split(';').map(c => c.split('=')[0].trim()).filter(n => /^_ga(_|$)/.test(n)).forEach(n => {
        ['', '; domain=' + location.hostname].forEach(d => { document.cookie = `${n}=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/${d}`; });
      });
    },
  };
  if(!aktif) return;

  function mulai(){
    if(jalan || ditolak()) return;
    jalan = true;
    // penggunanya banyak anak sekolah: semua fitur iklan dimatikan
    gtag('consent', 'default', {ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted'});
    gtag('js', new Date());
    // kunjungan (page_view) dikirim sendiri oleh tag Google; kalau dikirim lagi dari sini, hitungannya dobel
    gtag('config', ID_GA, {allow_google_signals: false, allow_ad_personalization_signals: false});
    antre.splice(0).forEach(([nama, isi]) => gtag('event', nama, isi));
    const s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID_GA;
    document.head.appendChild(s);
  }

  // halaman dengan ?bab=, ?kuis=, atau ?kelas= baru mendapat judul setelah datanya dimuat
  if(['bab', 'kuis', 'data', 'kelas'].some(k => P.has(k))){
    const judul = document.querySelector('title');
    if(judul) new MutationObserver((_, o) => { o.disconnect(); mulai(); }).observe(judul, {childList: true, characterData: true, subtree: true});
    setTimeout(mulai, 5000);
  } else mulai();

  /* ---------- kejadian di halaman pelajaran ---------- */
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('button'); if(!b) return;
    if(b.matches('.check .opt') && !b.matches('.right, .wrong') && !b.closest('.check').querySelector('.opt.right')) Analitik.catat('cek_dijawab', {hasil: 'benar' in b.dataset ? 'benar' : 'salah'});
    else if('video' in b.dataset) Analitik.catat('video_diputar', {video: b.dataset.video});
    else if('cetak' in b.dataset) Analitik.catat('rangkuman_dicetak');
  }, true);   // sebelum js/pelajaran.js mengubah tombolnya

  // klik di dalam iframe tidak sampai ke halaman ini, tetapi fokusnya pindah ke iframe itu
  const dicoba = new Set();
  addEventListener('blur', () => setTimeout(() => {
    const f = document.activeElement;
    if(!f || !f.matches('iframe.simframe') || dicoba.has(f)) return;
    dicoba.add(f);
    Analitik.catat('simulasi_dicoba', {simulasi: decodeURIComponent(new URL(f.src, location.href).pathname.split('/').pop().replace(/\.html$/, ''))});
  }));
})();
