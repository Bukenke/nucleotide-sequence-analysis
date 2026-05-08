const form = document.getElementById("analysis-form");
const resultBox = document.getElementById("result");
const errorBox = document.getElementById("error");

function showError(message) {
  errorBox.textContent = message;
  errorBox.classList.remove("hidden");
  resultBox.classList.add("hidden");
}

function showResult(payload) {
  resultBox.innerHTML = `
    <strong>Results (${payload.sequence_type})</strong><br>
    Length: ${payload.length} bases<br>
    GC Content: ${payload.gc_percent}%<br>
    Composition: A=${payload.counts.A}, ${payload.sequence_type === "DNA" ? "T" : "U"}=${
      payload.sequence_type === "DNA" ? payload.counts.T : payload.counts.U
    }, G=${payload.counts.G}, C=${payload.counts.C}<br><br>
    Reverse Complement: <code>${payload.reverse_complement}</code><br>
    RNA Transcript: <code>${payload.rna_transcript}</code><br>
    Protein Preview: <code>${payload.protein_preview}</code>
  `;
  resultBox.classList.remove("hidden");
  errorBox.classList.add("hidden");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const payload = {
    seq_type: document.getElementById("seq_type").value,
    sequence: document.getElementById("sequence").value,
  };

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await response.json();

    if (!response.ok) {
      showError(data.error || "Unable to calculate.");
      return;
    }

    showResult(data);
  } catch (error) {
    showError("Network error while calculating. Please try again.");
  }
});
