// frontend/script.js
async function uploadPDF() {
  const fileInput = document.getElementById("pdfFile");
  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  const res = await fetch("http://127.0.0.1:8000/upload/", {
    method: "POST",
    body: formData,
  });

  const data = await res.json();
  document.getElementById("response").innerText = data.message;
}

async function askQuestion() {
  const question = document.getElementById("question").value;
  const formData = new FormData();
  formData.append("question", question);

  const res = await fetch("http://127.0.0.1:8000/ask/", {
    method: "POST",
    body: formData,
  });

  const data = await res.json();
  document.getElementById("response").innerText = data.answer;
}

async function getSummary() {
  const res = await fetch("http://127.0.0.1:8000/summarize/");
  const data = await res.json();
  document.getElementById("response").innerText = data.summary;
}
async function clearVectorStore() {
  const res = await fetch("http://127.0.0.1:8000/clear/");
  const data = await res.json();
  document.getElementById("response").innerText = data.message;
}
