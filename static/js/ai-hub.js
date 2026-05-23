(function () {
  const cfg = window.LM_AI;
  if (!cfg) return;

  let selectedAgent = "accountant";
  let selectedWorkflow = "month_end_close";

  function post(url, body) {
    return fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": cfg.csrfToken,
      },
      body: JSON.stringify(body),
    }).then((r) => r.json().then((data) => ({ ok: r.ok, status: r.status, data })));
  }

  function showExtractions(el, extractions) {
    if (!el) return;
    if (extractions && Object.keys(extractions).length) {
      el.classList.remove("hidden");
      el.innerHTML =
        "<h3>Structured data</h3><pre class=\"extraction-pre\">" +
        JSON.stringify(extractions, null, 2) +
        "</pre>";
    } else {
      el.classList.add("hidden");
      el.innerHTML = "";
    }
  }

  function showResult(resultEl, extractEl, data, isError) {
    if (!resultEl) return;
    resultEl.classList.remove("hidden");
    if (isError) {
      showExtractions(extractEl, null);
      resultEl.textContent = data.error || "Request failed";
      resultEl.style.borderColor = "var(--error)";
      return;
    }
    showExtractions(extractEl, data.extractions || null);
    const text = data.response || data.text || data.result || "";
    const provider = data.provider ? `\n\n— ${data.provider}` : "";
    resultEl.textContent = (text || JSON.stringify(data, null, 2)) + provider;
    resultEl.style.borderColor = "";
  }

  function setLoading(btn, loading) {
    if (!btn) return;
    btn.disabled = loading;
    btn.dataset.originalText = btn.dataset.originalText || btn.textContent;
    btn.textContent = loading ? "Working…" : btn.dataset.originalText;
  }

  document.querySelectorAll(".agent-card").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".agent-card").forEach((b) => b.classList.remove("selected"));
      btn.classList.add("selected");
      selectedAgent = btn.dataset.agent;
    });
  });
  document.querySelector(".agent-card")?.classList.add("selected");

  document.querySelectorAll(".workflow-card").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".workflow-card").forEach((b) => b.classList.remove("selected"));
      btn.classList.add("selected");
      selectedWorkflow = btn.dataset.workflow;
    });
  });
  document.querySelector(".workflow-card")?.classList.add("selected");

  const chatBtn = document.getElementById("chat-send");
  chatBtn?.addEventListener("click", async () => {
    const prompt = document.getElementById("chat-prompt").value.trim();
    const out = document.getElementById("chat-result");
    const ext = document.getElementById("chat-extractions");
    if (!prompt) return;
    setLoading(chatBtn, true);
    out.textContent = "Processing inquiry…";
    out.classList.remove("hidden");
    const { ok, data } = await post(cfg.chatUrl, {
      prompt,
      module: document.getElementById("chat-module").value,
      provider: document.getElementById("chat-provider").value,
    });
    showResult(out, ext, data, !ok);
    setLoading(chatBtn, false);
  });

  const agentBtn = document.getElementById("agent-send");
  agentBtn?.addEventListener("click", async () => {
    const message = document.getElementById("agent-message").value.trim();
    const out = document.getElementById("agent-result");
    const ext = document.getElementById("agent-extractions");
    if (!message) return;
    setLoading(agentBtn, true);
    out.textContent = "Running assistant…";
    out.classList.remove("hidden");
    const { ok, data } = await post(cfg.agentUrl, {
      agent_id: selectedAgent,
      message,
    });
    showResult(out, ext, data, !ok);
    setLoading(agentBtn, false);
  });

  const wfBtn = document.getElementById("workflow-run");
  wfBtn?.addEventListener("click", async () => {
    const out = document.getElementById("workflow-result");
    const ext = document.getElementById("workflow-extractions");
    setLoading(wfBtn, true);
    out.textContent = "Executing workflow…";
    out.classList.remove("hidden");
    const { ok, data } = await post(cfg.workflowUrl, {
      workflow_id: selectedWorkflow,
      business_data: document.getElementById("workflow-data").value.trim(),
    });
    showResult(out, ext, data, !ok);
    setLoading(wfBtn, false);
  });
})();
