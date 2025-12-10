// 🌸 AI Skincare Chatbot Script
const chatBox = document.getElementById("chat-box");
const input = document.getElementById("userInput");

// ✨ Utility: Add a message bubble
function addMessage(message, sender = "bot") {
  const div = document.createElement("div");
  div.classList.add(sender === "bot" ? "bot-message" : "user-message");
  div.innerHTML = message;
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

// ✨ Bot intro message
window.onload = () => {
  addMessage("Hi beautiful 🌸! I’m your AI Skincare Buddy 💧<br>Tell me about yourself — how many hours do you sleep, drink water, and how’s your environment?");
};

// ✉️ Send message to Flask
async function sendMessage() {
  const text = input.value.trim();
  if (!text) return;

  // User message
  addMessage(text, "user");
  input.value = "";

  // Show thinking message
  addMessage("Analyzing your skin lifestyle... 💭", "bot");

  // 🌿 Simple demo logic — in future, you can replace with actual form or NLP
  const userData = {
    sleep: 6.5,
    water: 1.8,
    diet: 3,
    pollution: 4,
    temp: 30,
    humidity: 65,
    skin_type: "Oily"
  };

  // ⏳ Fetch prediction from Flask
  const res = await fetch("/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(userData)
  });

  const data = await res.json();

  // 💖 Display AI’s reply
  addMessage(
    `🌼 <b>Predicted Skin Condition:</b> ${data.condition}<br><br>
     ${data.remedy}<br><br>
     🌞 <b>Morning Routine:</b> ${data.routine_m}<br>
     🌙 <b>Night Routine:</b> ${data.routine_n}`,
    "bot"
  );
}

// ✨ Enter key support
input.addEventListener("keypress", (e) => {
  if (e.key === "Enter") sendMessage();
});
