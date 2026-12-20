const splash = document.getElementById("splash");
window.addEventListener("load", () => {
  window.setTimeout(() => splash.classList.add("hide"), 900);
});

async function checkBackend() {
  const status = document.getElementById("api-status");
  const result = document.getElementById("api-result");
  try {
    const response = await fetch("/api/health");
    if (!response.ok) throw new Error("Backend returned an error");
    const data = await response.json();
    status.textContent = "TASHI core online";
    result.textContent = `${data.message} API status: ${data.status}.`;
  } catch (error) {
    status.textContent = "Backend connection unavailable";
    result.textContent = "Start the FastAPI server, then try again.";
  }
}

document.getElementById("check-api").addEventListener("click", checkBackend);
checkBackend();
