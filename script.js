(() => {
  const menuButton = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".site-nav");
  if (menuButton && nav) {
    menuButton.addEventListener("click", () => {
      const open = menuButton.getAttribute("aria-expanded") === "true";
      menuButton.setAttribute("aria-expanded", String(!open));
      menuButton.setAttribute("aria-label", open ? "Abrir menu" : "Fechar menu");
      nav.classList.toggle("is-open", !open);
    });
    nav.querySelectorAll("a").forEach(link => link.addEventListener("click", () => {
      menuButton.setAttribute("aria-expanded", "false");
      menuButton.setAttribute("aria-label", "Abrir menu");
      nav.classList.remove("is-open");
    }));
  }

  const year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  const form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", event => {
      event.preventDefault();
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      if (!data.get("consentimento")) {
        document.getElementById("form-status").textContent = "Marque o consentimento para continuar.";
        return;
      }
      const fields = [
        ["Nome", data.get("nome")],
        ["Empresa", data.get("empresa")],
        ["Telefone", data.get("telefone")],
        ["E-mail", data.get("email")],
        ["Cidade/Estado", data.get("cidade")],
        ["Solução de interesse", data.get("solucao")],
        ["Necessidade", data.get("mensagem")]
      ];
      const message = "Olá! Gostaria de conversar com a CDT Serviços Integrados.\n\n" +
        fields.filter(([, value]) => String(value || "").trim()).map(([label, value]) => label + ": " + String(value).trim()).join("\n");
      const url = "https://wa.me/5541988388951?text=" + encodeURIComponent(message);
      document.getElementById("form-status").textContent = "Abrindo o WhatsApp para você revisar e enviar sua mensagem.";
      window.open(url, "_blank", "noopener,noreferrer");
    });
  }
})();