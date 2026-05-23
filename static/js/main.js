document.addEventListener("DOMContentLoaded", () => {
  const forms = document.querySelectorAll(".form-stack, .auth-card form");
  forms.forEach((form) => {
    form.querySelectorAll("input, select, textarea").forEach((el) => {
      if (el.type === "checkbox") return;
      if (!el.className) {
        const tag = el.tagName.toLowerCase();
        if (tag === "select") el.classList.add("form-select");
        else if (tag === "textarea") el.classList.add("form-textarea");
        else el.classList.add("form-input");
      }
    });
  });
});
