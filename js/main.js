// Aprimoramento progressivo: sem JavaScript o conteúdo continua todo visível.
document.documentElement.classList.add('js');

const $ = (s, raiz = document) => raiz.querySelector(s);
const $$ = (s, raiz = document) => [...raiz.querySelectorAll(s)];

// Menu móvel
const botaoMenu = $('.menu-botao');
const menu = $('#menu');
const telaEstreita = matchMedia('(max-width: 759px)');

function alternarMenu(abrir) {
  botaoMenu.setAttribute('aria-expanded', String(abrir));
  botaoMenu.textContent = abrir ? 'Fechar' : 'Menu';
  menu.classList.toggle('aberto', abrir);
  // Com o menu aberto, o resto da página sai da ordem de foco.
  $$('main, footer').forEach((el) => { el.inert = abrir; });
}

botaoMenu.hidden = false;
botaoMenu.addEventListener('click', () => alternarMenu(botaoMenu.getAttribute('aria-expanded') !== 'true'));
menu.addEventListener('click', (e) => { if (e.target.closest('a')) alternarMenu(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && menu.classList.contains('aberto')) {
    alternarMenu(false);
    botaoMenu.focus();
  }
});
telaEstreita.addEventListener('change', () => alternarMenu(false));

// Abas do cardápio (padrão WAI-ARIA)
const lista = $('[role="tablist"]');
const abas = $$('[role="tab"]');

function selecionar(aba, focar = false) {
  abas.forEach((a) => {
    const ativa = a === aba;
    a.setAttribute('aria-selected', String(ativa));
    a.tabIndex = ativa ? 0 : -1;
    $(`#${a.getAttribute('aria-controls')}`).hidden = !ativa;
  });
  if (focar) aba.focus();
}

abas.forEach((aba, i) => {
  const painel = $(`#${aba.getAttribute('aria-controls')}`);
  painel.setAttribute('role', 'tabpanel');
  painel.setAttribute('aria-labelledby', aba.id);
  painel.tabIndex = 0;
  aba.addEventListener('click', () => selecionar(aba));
  aba.addEventListener('keydown', (e) => {
    const destino = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: abas.length - 1 }[e.key];
    if (destino === undefined) return;
    e.preventDefault();
    selecionar(abas[(destino + abas.length) % abas.length], true);
  });
});
lista.hidden = false;
selecionar(abas[0]);

// Galeria ampliável
const visor = $('.visor');
$$('[data-ampliar]').forEach((link) => {
  link.addEventListener('click', (e) => {
    e.preventDefault();
    const img = $('img', link);
    $('img', visor).src = link.href;
    $('img', visor).alt = img.alt;
    $('figcaption', visor).textContent = $('span', link).textContent;
    visor.showModal();
  });
});
visor.addEventListener('click', (e) => { if (e.target === visor) visor.close(); });

// Formulário demonstrativo
const form = $('.formulario');
const campos = $$('input, textarea', form);
const status = $('.status', form);

function mensagemDeErro(campo) {
  const valor = campo.value.trim();
  if (!valor) return 'Preencha este campo.';
  if (campo.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(valor)) return 'Use um e-mail como nome@exemplo.com.';
  if (campo.minLength > 0 && valor.length < campo.minLength) return `Escreva pelo menos ${campo.minLength} caracteres.`;
  return '';
}

function validar(campo) {
  const erro = mensagemDeErro(campo);
  campo.setAttribute('aria-invalid', String(Boolean(erro)));
  $(`#e-${campo.id}`).textContent = erro;
  return !erro;
}

campos.forEach((campo) => campo.addEventListener('input', () => {
  status.textContent = '';
  if (campo.getAttribute('aria-invalid') === 'true') validar(campo);
}));

form.addEventListener('submit', (e) => {
  e.preventDefault();
  const invalidos = campos.filter((c) => !validar(c));
  if (invalidos.length) {
    status.textContent = '';
    invalidos[0].focus();
    return;
  }
  form.reset();
  campos.forEach((c) => c.removeAttribute('aria-invalid'));
  status.textContent = 'Tudo certo na validação. Demonstração: nada foi enviado.';
});
$('[type="submit"]', form).disabled = false;

// Revelação suave ao rolar
const alvos = $$('.revelar');
if ('IntersectionObserver' in window) {
  const observador = new IntersectionObserver((entradas) => {
    entradas.filter((e) => e.isIntersecting).forEach((e) => {
      e.target.classList.add('visivel');
      observador.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -8% 0px' });
  alvos.forEach((el) => observador.observe(el));
} else {
  alvos.forEach((el) => el.classList.add('visivel'));
}
