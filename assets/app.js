document.getElementById("prepare").addEventListener("click", () => {
  const payload = {
    function: "resolve_market",
    args: [
      document.getElementById("market").value.trim(),
      document.getElementById("question").value.trim(),
      document.getElementById("criteriaUrl").value.trim(),
      document.getElementById("outcomeUrl").value.trim(),
    ],
  };
  document.getElementById("payload").textContent = JSON.stringify(payload, null, 2);
});
