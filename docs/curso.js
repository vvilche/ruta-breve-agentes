
(function(){
  // copiar codigo
  document.querySelectorAll('figure.codeblock .copiar').forEach(function(btn){
    btn.addEventListener('click', function(){
      var code = btn.closest('figure').querySelector('code').innerText;
      navigator.clipboard.writeText(code).then(function(){
        var t = btn.textContent; btn.textContent = 'copiado'; setTimeout(function(){btn.textContent = t;},1200);
      });
    });
  });

  // corregir quiz
  document.querySelectorAll('button.corregir').forEach(function(btn){
    btn.addEventListener('click', function(){
      var mid = btn.dataset.modulo;
      var quiz = btn.closest('.quiz');
      var preguntas = quiz.querySelectorAll('.preg');
      var bien = 0, sinResponder = 0;
      preguntas.forEach(function(p){
        var correcta = parseInt(p.dataset.correcta, 10);
        var marcada = p.querySelector('input:checked');
        var fb = p.querySelector('.fb');
        p.querySelectorAll('.op').forEach(function(op){ op.classList.remove('bien','mal'); });
        if(!marcada){ sinResponder++; }
        p.querySelectorAll('.op').forEach(function(op, idx){
          if(idx === correcta) op.classList.add('bien');
          if(marcada && parseInt(marcada.value,10) === idx && idx !== correcta) op.classList.add('mal');
        });
        if(marcada && parseInt(marcada.value,10) === correcta){ bien++; }
        fb.className = 'fb mostrar ' + ((marcada && parseInt(marcada.value,10) === correcta) ? 'ok' : 'no');
        fb.innerHTML = '<b>' + (marcada && parseInt(marcada.value,10) === correcta ? 'Correcto.' : 'No era esa.') + '</b> ' + p.dataset.exp;
      });
      var total = preguntas.length;
      var res = quiz.querySelector('.resultado');
      var pct = Math.round(100*bien/total);
      var msg = 'Resultado: ' + bien + ' de ' + total + ' (' + pct + '%).';
      if(sinResponder) msg += ' ' + sinResponder + ' sin responder.';
      msg += pct >= 70 ? ' Aprobado.' : ' Repasa lo explicado arriba antes de seguir.';
      res.textContent = msg;
      var clave = 'ruta-breve-progreso';
      var prog = JSON.parse(localStorage.getItem(clave) || '{}');
      prog[mid] = {bien: bien, total: total, pct: pct};
      localStorage.setItem(clave, JSON.stringify(prog));
    });
  });
})();
