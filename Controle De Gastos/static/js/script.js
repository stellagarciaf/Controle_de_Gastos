document.addEventListener("DOMContentLoaded", () => {

  document.querySelectorAll(".ano-btn").forEach(botao => {
    botao.addEventListener("click", () => {
      const conteudo = botao.parentElement.querySelector(".ano-conteudo");
      conteudo.classList.toggle("aberto");
    });
  });

  document.querySelectorAll(".mes-btn").forEach(botao => {
    botao.addEventListener("click", () => {
      const conteudo = botao.parentElement.querySelector(".mes-conteudo");
      conteudo.classList.toggle("aberto");
    });
  });

});