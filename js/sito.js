/* testata, menù e piè di pagina del sito, dentro l'app */
(function () {
  'use strict';

  var MENU = '<details class="sito-menu">' +
    '<summary>Menù</summary>' +
    '<nav class="menu-pannello" aria-label="Menù del sito"><ul>' +
    '<li><a href="/">Home</a></li>' +
    '<li><a href="/chi-sono.html">Chi sono</a></li>' +
    '<li><p class="menu-titolo">Cosa faccio</p><ul class="menu-due">' +
      '<li><a href="/formazione.html">Formazione</a></li>' +
      '<li><a href="/scuole.html">Per le scuole</a></li>' +
      '<li><a href="/consulenza.html">Consulenza</a></li>' +
      '<li><a href="/progetti.html">Progetti</a></li>' +
      '<li><a href="/grafica.html">Grafica</a></li>' +
      '<li><p class="menu-titolo menu-titolo-2">I miei lavori</p><ul class="menu-tre">' +
        '<li><a href="/officine/index.html">Officine Asva</a></li>' +
        '<li><a href="/studenti/index.html">Esercitatore</a></li>' +
        '<li><a href="/asvanorsk/">Asvanorsk</a></li>' +
        '<li><a href="/italiano/">Piano piano</a></li>' +
        '<li><a href="/beamboard/">Beamboard</a></li>' +
        '<li><a href="/scrittura/">Semargine</a></li>' +
      '</ul></li>' +
    '</ul></li>' +
    '<li><a href="/contatti.html">Contatti</a></li>' +
    '</ul></nav></details>';

  var PIEDE = '<div class="dentro">' +
    '<span>© 2026 Aldo Dadone</span>' +
    '<span>Sito realizzato seguendo le linee guida W3C per il web sostenibile, senza cookie e senza tracciamenti.</span>' +
    '<span><a href="/cv/Aldo_Dadone_CV_Formatore.pdf">Curriculum (PDF)</a></span>' +
    '</div>';

  function segnaPagina() {
    var voci = document.querySelectorAll('.sito-menu .menu-pannello a');
    var qui = location.pathname;
    var migliore = null;
    var lunghezza = 0;
    for (var i = 0; i < voci.length; i++) {
      var a = voci[i];
      var dove = new URL(a.href, location.href).pathname;
      var uguale = dove === '/' ? qui === '/' : qui.indexOf(dove) === 0;
      if (uguale && dove.length > lunghezza) { migliore = a; lunghezza = dove.length; }
    }
    if (migliore) migliore.setAttribute('aria-current', 'page');
  }

  /* il Menù sta in un angolo fisso, nello stesso punto del resto del sito,
     anche nelle schermate dell'app che non hanno la barra in alto */
  function montaMenu() {
    if (document.querySelector('details.sito-menu')) return;
    var angolo = document.createElement('div');
    angolo.className = 'sito-angolo';
    angolo.innerHTML = MENU;
    document.body.appendChild(angolo);
    segnaPagina();
  }

  function montaPiede() {
    if (document.querySelector('footer.sito-piede')) return;
    var f = document.createElement('footer');
    f.className = 'sito-piede';
    f.innerHTML = PIEDE;
    document.body.appendChild(f);
  }

  function collega() {
    var d = document.querySelector('details.sito-menu');
    if (!d || d.dataset.pronto) return;
    d.dataset.pronto = '1';
    var s = d.querySelector('summary');
    function segna() { s.setAttribute('aria-expanded', d.open ? 'true' : 'false'); }
    segna();
    d.addEventListener('toggle', segna);
    document.addEventListener('pointerdown', function (e) {
      if (d.open && !d.contains(e.target)) d.open = false;
    }, true);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && d.open) { d.open = false; s.focus({ preventScroll: true }); }
    });
  }

  function avvia() {
    montaMenu();
    montaPiede();
    collega();
  }

  var giri = 0;
  var orologio = window.setInterval(function () {
    avvia();
    if (++giri > 120) window.clearInterval(orologio);
  }, 1000);

  if (document.body) avvia();
  else document.addEventListener('DOMContentLoaded', avvia);
})();
