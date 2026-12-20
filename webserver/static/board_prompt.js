(() => {
  const prompt = document.getElementById("research-prompt");
  const status = document.getElementById("prompt-status");
  document.getElementById("copy-prompt").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(prompt.value);
      status.textContent = "Prompt copied.";
    } catch {
      document.getElementById("prompt-preview").open = true;
      prompt.focus();
      prompt.select();
      status.textContent = "Text selected. Press Ctrl+C or Cmd+C to copy.";
    }
  });
  document.getElementById("download-prompt").addEventListener("click", (event) => {
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([prompt.value], {type: "text/plain;charset=utf-8"}));
    link.download = event.currentTarget.dataset.filename;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  });
})();
