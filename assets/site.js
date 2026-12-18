// Energy level picker on the home page. Without it the page shows "low".
document.querySelectorAll('.lvl').forEach(function (btn) {
  btn.addEventListener('click', function () {
    document.querySelectorAll('.lvl').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
    document.getElementById('msg').textContent = btn.dataset.msg;
  });
});
