(() => {
  const widget = document.getElementById("assistant-widget");
  if (!widget) return;

  const panel = widget.querySelector("[data-assistant-panel]");
  const launcher = widget.querySelector("[data-assistant-open].assistant-launcher");
  const input = widget.querySelector("#assistant-question");
  const form = widget.querySelector("[data-assistant-form]");
  const messages = widget.querySelector("[data-assistant-messages]");
  const status = widget.querySelector("[data-assistant-status]");
  const submit = widget.querySelector("[data-assistant-submit]");
  const history = [];

  const open = () => {
    panel.hidden = false;
    launcher.setAttribute("aria-expanded", "true");
    input.focus();
  };
  const close = () => {
    panel.hidden = true;
    launcher.setAttribute("aria-expanded", "false");
    launcher.focus();
  };
  const addMessage = (text, kind) => {
    const message = document.createElement("p");
    message.className = `assistant-message assistant-message-${kind}`;
    message.textContent = text;
    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;
  };

  widget.querySelectorAll("[data-assistant-open]").forEach((button) => {
    button.addEventListener("click", open);
  });
  widget.querySelector("[data-assistant-close]").addEventListener("click", close);

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const question = input.value.trim();
    if (!question || submit.disabled) return;

    addMessage(question, "user");
    input.value = "";
    submit.disabled = true;
    status.textContent = "Consultando al asistente…";

    try {
      const csrfToken = form.querySelector("[name=csrfmiddlewaretoken]").value;
      const response = await fetch(widget.dataset.endpoint, {
        method: "POST",
        credentials: "same-origin",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfToken,
        },
        body: JSON.stringify({ question, history: history.slice(-6) }),
      });
      const result = await response.json();
      if (!response.ok) throw new Error(result.error || "No se pudo obtener una respuesta.");

      addMessage(result.answer, "response");
      history.push({ role: "user", content: question });
      history.push({ role: "assistant", content: result.answer });
      if (history.length > 6) history.splice(0, history.length - 6);
      status.textContent = "";
    } catch (error) {
      addMessage(error.message || "El asistente no está disponible.", "error");
      status.textContent = "";
    } finally {
      submit.disabled = false;
      input.focus();
    }
  });

  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      form.requestSubmit();
    }
  });
})();
