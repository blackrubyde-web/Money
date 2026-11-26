// Shared helpers for all games
window.PG = {
  paypal: 'https://www.paypal.me/ThomasRuediger002',
  best(key, value) {
    let b = 0;
    try { b = Number(localStorage.getItem('pg_best_' + key)) || 0; } catch (e) {}
    if (value !== undefined && value > b) {
      b = value;
      try { localStorage.setItem('pg_best_' + key, String(b)); } catch (e) {}
    }
    return b;
  },
  colors: ['#ffcc33', '#ff5c8a', '#39d0d8', '#7ddc5a', '#a78bfa', '#ff8a3d'],
  pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; },
  share(text) {
    const url = location.href.split('#')[0];
    if (navigator.share) {
      navigator.share({ title: document.title, text, url }).catch(() => {});
    } else if (navigator.clipboard) {
      navigator.clipboard.writeText(text + ' ' + url).then(() => alert('Link kopiert – schick ihn deinen Freunden!'));
    }
  }
};
