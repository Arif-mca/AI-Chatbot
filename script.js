async function sendMessage() {
  const userInput = document.getElementById("userInput");
  const chatlog = document.getElementById("chatlog");

  const message = userInput.value.trim();
  if (!message) return;

  chatlog.innerHTML += `<div class='user'>You: ${message}</div>`;
  userInput.value = "";

  const response = await fetch("/get", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ msg: message })
  });
  const data = await response.json();

  chatlog.innerHTML += `<div class='bot'>Bot: ${data.response}</div>`;
  chatlog.scrollTop = chatlog.scrollHeight;
}
