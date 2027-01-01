// Energy level and theme picker on the home page. Without it the page shows "low" with the battery.
(function () {
  var looks = document.querySelector('.looks');
  if (!looks) return;
  var levels = document.querySelectorAll('.lvl'), tabs = looks.querySelectorAll('button'), level = 2, theme = 0;
  function press(list, n) { list.forEach(function (b, i) { b.setAttribute('aria-pressed', i === n ? 'true' : 'false'); }); }
  function draw() {
    press(levels, level);
    press(tabs, theme);
    levels.forEach(function (b) {
      Array.prototype.forEach.call(b.querySelector('.look').children, function (el, i) { el.hidden = i !== theme; });
    });
    document.getElementById('msg').textContent = JSON.parse(levels[level].dataset.msgs)[theme];
  }
  levels.forEach(function (b, i) { b.addEventListener('click', function () { level = i; draw(); }); });
  tabs.forEach(function (b, i) { b.addEventListener('click', function () { theme = i; draw(); }); });
  looks.hidden = false;
})();

// Animation at the top of the home page: real app screens, then the picture the other person gets. Runs only while it is visible.
(function () {
  var demo = document.querySelector('.demo');
  if (!demo || !('IntersectionObserver' in window)) return;
  var all = function (q) { return Array.prototype.slice.call(demo.querySelectorAll(q)); };
  var shots = all('.shot'), caps = all('.caps p'), sent = demo.querySelector('.sent'), finger = demo.querySelector('.finger');
  var button = demo.querySelector('.pp'), spots = JSON.parse(demo.dataset.spots);
  // [time on screen in ms, caption]; the first seven are app screens, the last is the picture that was sent.
  var steps = [[1700, 0], [1800, 0], [1700, 1], [1700, 1], [1700, 1], [1700, 2], [2600, 2], [4800, 3]];
  var step = -1, timers = [], visible = false, ready = false;
  var paused = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function toggle(el, on, name) { el.classList.toggle(name || 'on', on); }
  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function stop() { timers.forEach(clearTimeout); timers = []; toggle(finger, false); toggle(finger, false, 'down'); }

  function show(n) {
    stop();
    step = n;
    var time = steps[n][0], done = n > 6;
    shots.forEach(function (s, i) { toggle(s, i === n || (done && i === 6)); });
    caps.forEach(function (c, i) { toggle(c, i === steps[n][1]); });
    toggle(demo, done, 'done');
    if (!done) {
      finger.style.left = spots[n][0] + '%';
      finger.style.top = spots[n][1] + '%';
      later(function () { toggle(finger, true); }, time - 850);
      later(function () { toggle(finger, true, 'down'); }, time - 300);
    }
    later(function () { show((n + 1) % steps.length); }, time);
  }

  function update() {
    toggle(button, paused, 'paused');
    button.setAttribute('aria-label', paused ? button.dataset.play : button.dataset.pause);
    if (paused || !visible || document.hidden) stop();
    else if (ready && !timers.length) show(step < 0 ? 0 : step);
  }

  function load() {
    var pics = shots.concat(sent), left = pics.length;
    pics.forEach(function (s) {
      function done() { if (!--left) { ready = true; update(); } }
      if (s.dataset.src) { s.onload = s.onerror = done; s.src = s.dataset.src; s.removeAttribute('data-src'); } else done();
    });
  }

  button.hidden = false;
  button.addEventListener('click', function () { paused = !paused; update(); });
  document.addEventListener('visibilitychange', update);
  new IntersectionObserver(function (e) {
    visible = e[e.length - 1].isIntersecting;
    if (visible && load) { var first = load; load = null; first(); }
    update();
  }, { threshold: 0.35 }).observe(demo);
  update();
})();
