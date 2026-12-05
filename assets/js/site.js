(() => {
  const phone = "5541985015076";
  const baseMessage = "Olá, quero solicitar um orçamento de apoio acadêmico.";
  const button = document.querySelector(".menu-toggle");
  const nav = document.querySelector("#primary-nav");

  if (button && nav) {
    button.addEventListener("click", () => {
      const expanded = button.getAttribute("aria-expanded") === "true";
      button.setAttribute("aria-expanded", String(!expanded));
      nav.classList.toggle("is-open", !expanded);
      button.setAttribute("aria-label", expanded ? "Abrir menu" : "Fechar menu");
    });
    nav.addEventListener("click", event => {
      if (event.target.closest("a")) {
        button.setAttribute("aria-expanded", "false");
        button.setAttribute("aria-label", "Abrir menu");
        nav.classList.remove("is-open");
      }
    });
  }

  const money = value => new Intl.NumberFormat("pt-BR", {
    style: "currency", currency: "BRL", maximumFractionDigits: 0
  }).format(value);

  const quotePageInputs = [...document.querySelectorAll("[data-quote-pages]")];
  const quoteForm = document.querySelector("[data-quote-form]");
  const quoteLink = document.querySelector("#quote-whatsapp");

  function updateQuote(input) {
    const pages = Number.parseInt(input.value, 10);
    const scope = input.closest(".quote-widget, .quote-form");
    const output = scope?.querySelector("[data-quote-output]");
    if (!output) return;
    if (!Number.isFinite(pages) || pages < 1 || pages > 500) {
      output.textContent = "Informe de 1 a 500 páginas";
      return;
    }
    const low = pages * 10;
    const high = pages * 40;
    output.textContent = `${money(low)}–${money(high)}`;

    if (quoteForm && quoteLink && scope === quoteForm) {
      const service = quoteForm.querySelector("#quote-service")?.value || "Ainda não definido";
      const state = quoteForm.querySelector("#quote-state")?.value || "Não informado";
      const deadline = quoteForm.querySelector("#quote-deadline")?.value || "Não informado";
      const message = [
        baseMessage,
        `Serviço: ${service}`,
        `Páginas aproximadas: ${pages}`,
        `Estado: ${state}`,
        `Prazo: ${deadline}`,
        `Faixa inicial exibida: ${money(low)} a ${money(high)}`
      ].join("\n");
      quoteLink.href = `https://wa.me/${phone}?text=${encodeURIComponent(message)}`;
    }
  }

  quotePageInputs.forEach(input => {
    updateQuote(input);
    input.addEventListener("input", () => updateQuote(input));
    input.addEventListener("change", () => updateQuote(input));
  });
  quoteForm?.querySelectorAll("select, input[type=date]").forEach(input => {
    input.addEventListener("change", () => {
      const pagesInput = quoteForm.querySelector("[data-quote-pages]");
      if (pagesInput) updateQuote(pagesInput);
    });
  });
  quoteForm?.addEventListener("submit", event => event.preventDefault());

  const regionSelect = document.querySelector("#region-filter");
  const stateSelect = document.querySelector("#state-filter");
  const institutionSearch = document.querySelector("#institution-search");
  const directoryStatus = document.querySelector("#directory-status");
  const directoryWhatsApp = document.querySelector("#directory-whatsapp");
  const stateButtons = [...document.querySelectorAll(".state-button")];
  let selectedState = "";
  let selectedStateName = "";
  let selectedRegion = "";

  function updateDirectoryLink() {
    if (!directoryWhatsApp) return;
    const institution = institutionSearch?.value.trim();
    const state = selectedStateName || stateSelect?.selectedOptions?.[0]?.textContent.replace(/\s\([A-Z]{2}\)$/, "");
    const region = regionSelect?.value || selectedRegion;
    const details = [
      baseMessage,
      institution ? `Universidade: ${institution}` : "",
      state ? `Estado: ${state}` : "",
      region && !state ? `Região: ${region}` : ""
    ].filter(Boolean).join("\n");
    directoryWhatsApp.href = `https://wa.me/${phone}?text=${encodeURIComponent(details)}`;
  }

  function updateDirectory() {
    if (!directoryStatus) return;
    const search = institutionSearch?.value.trim() || "";
    const regionName = regionSelect?.value || selectedRegion || "sua região";
    const stateName = selectedStateName || stateSelect?.selectedOptions?.[0]?.textContent || "seu estado";
    const regionFilter = regionSelect?.value || selectedRegion;

    stateButtons.forEach(item => {
      item.hidden = Boolean(regionFilter && item.dataset.region !== regionFilter);
    });
    stateSelect?.querySelectorAll("option[data-region]").forEach(option => {
      option.hidden = Boolean(regionFilter && option.dataset.region !== regionFilter);
    });

    if (search) {
      directoryStatus.textContent = `Universidade informada: ${search}. A equipe confirma o manual e as regras oficiais antes de orientar o atendimento.`;
    } else if (selectedState || stateSelect?.value) {
      directoryStatus.textContent = `Estado selecionado: ${stateName}. O guia institucional será preparado com base nas fontes oficiais da universidade.`;
    } else if (regionSelect?.value) {
      directoryStatus.textContent = `Região selecionada: ${regionName}. Escolha um estado ou peça um orçamento para sua universidade.`;
    } else {
      directoryStatus.textContent = "Selecione a região e o estado, ou informe o nome da universidade para incluir esses dados no pedido.";
    }
    updateDirectoryLink();
  }

  stateButtons.forEach(item => item.addEventListener("click", () => {
    selectedState = item.dataset.state || "";
    selectedStateName = item.dataset.stateName || "";
    selectedRegion = item.dataset.region || "";
    if (stateSelect) stateSelect.value = selectedState;
    if (regionSelect) regionSelect.value = selectedRegion;
    stateButtons.forEach(button => button.classList.toggle("is-selected", button === item));
    updateDirectory();
  }));

  regionSelect?.addEventListener("change", () => {
    selectedRegion = regionSelect.value;
    selectedState = "";
    selectedStateName = "";
    if (stateSelect) stateSelect.value = "";
    stateButtons.forEach(item => item.classList.remove("is-selected"));
    updateDirectory();
  });
  stateSelect?.addEventListener("change", () => {
    const selected = stateSelect.selectedOptions[0];
    selectedState = stateSelect.value;
    selectedStateName = selected?.textContent.replace(/\s\([A-Z]{2}\)$/, "") || "";
    selectedRegion = selected?.dataset.region || "";
    if (regionSelect) regionSelect.value = selectedRegion;
    stateButtons.forEach(item => item.classList.toggle("is-selected", item.dataset.state === selectedState));
    updateDirectory();
  });
  institutionSearch?.addEventListener("input", updateDirectory);

  const cookieKey = "cctm-cookie-consent-v1";
  const banner = document.querySelector("#cookie-consent");
  const dialog = document.querySelector("#cookie-dialog");
  const analytics = document.querySelector("#cookie-analytics");
  const marketing = document.querySelector("#cookie-marketing");
  const readConsent = () => {
    try { return JSON.parse(localStorage.getItem(cookieKey) || "null"); }
    catch { return null; }
  };
  const saveConsent = preferences => {
    try {
      localStorage.setItem(cookieKey, JSON.stringify({
        essential: true,
        analytics: Boolean(preferences.analytics),
        marketing: Boolean(preferences.marketing),
        savedAt: new Date().toISOString()
      }));
    } catch { /* Private browsing can block local storage. */ }
    if (banner) banner.hidden = true;
    document.body.classList.remove("cookie-open");
    if (dialog?.open) dialog.close();
  };
  const initialConsent = readConsent();
  if (banner && !initialConsent) {
    banner.hidden = false;
    document.body.classList.add("cookie-open");
  }

  function openCookieSettings() {
    const current = readConsent();
    if (analytics) analytics.checked = Boolean(current?.analytics);
    if (marketing) marketing.checked = Boolean(current?.marketing);
    if (dialog?.showModal) dialog.showModal();
    else if (dialog) dialog.setAttribute("open", "");
  }

  document.querySelectorAll("[data-cookie-accept]").forEach(control => {
    control.addEventListener("click", () => saveConsent({ analytics: true, marketing: true }));
  });
  document.querySelectorAll("[data-cookie-reject]").forEach(control => {
    control.addEventListener("click", () => saveConsent({ analytics: false, marketing: false }));
  });
  document.querySelectorAll("[data-cookie-customize], [data-cookie-open]").forEach(control => {
    control.addEventListener("click", openCookieSettings);
  });
  document.querySelectorAll("[data-cookie-save]").forEach(control => {
    control.addEventListener("click", () => saveConsent({
      analytics: analytics?.checked,
      marketing: marketing?.checked
    }));
  });
  document.querySelectorAll("[data-cookie-close]").forEach(control => {
    control.addEventListener("click", () => dialog?.close());
  });
  dialog?.addEventListener("click", event => {
    if (event.target === dialog) dialog.close();
  });

  const year = document.querySelector("#year");
  if (year) year.textContent = new Date().getFullYear();
})();
