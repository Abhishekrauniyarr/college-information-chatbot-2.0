const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const conversation = document.getElementById("conversation");

const suggestionToggle = document.getElementById("suggestionToggle");
const suggestionList = document.getElementById("suggestionList");

// Slide the suggested questions open and closed.
suggestionToggle.addEventListener("click", () => {
    const isOpen = suggestionToggle.getAttribute("aria-expanded") === "true";

    suggestionToggle.setAttribute("aria-expanded", String(!isOpen));
    suggestionList.classList.toggle("is-collapsed", isOpen);
});

// Add one message to the conversation.
function addMessage(text, sender) {
    const row = document.createElement("article");
    row.className = `message-row ${sender}-row`;

    const content = document.createElement("div");
    content.className = "message-content";

    const name = document.createElement("span");
    name.className = "message-name";
    name.textContent = sender === "user" ? "You" : "College assistant";

    const bubble = document.createElement("div");
    bubble.className = `message-bubble ${sender}-bubble`;

    // textContent keeps user input as text instead of interpreting it as HTML.
    bubble.textContent = text;

    if (sender === "bot") {
        const avatar = document.createElement("div");
        avatar.className = "message-avatar";
        avatar.textContent = "G";
        avatar.setAttribute("aria-hidden", "true");
        row.appendChild(avatar);
    }

    content.appendChild(name);
    content.appendChild(bubble);
    row.appendChild(content);
    conversation.appendChild(row);

    conversation.scrollTop = conversation.scrollHeight;
}

// Send a question to the Flask endpoint.
async function sendQuestion(question) {
    const cleanQuestion = question.trim();

    if (!cleanQuestion) {
        return;
    }

    addMessage(cleanQuestion, "user");
    messageInput.value = "";
    sendButton.disabled = true;
    sendButton.querySelector("span").textContent = "Sending";

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: cleanQuestion })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.reply || "The question could not be sent.");
        }

        addMessage(data.reply, "bot");

    } catch (error) {
        addMessage(error.message || "Could not connect to the server. Please try again.", "bot");
    } finally {
        sendButton.disabled = false;
        sendButton.querySelector("span").textContent = "Send";
        messageInput.focus();
    }
}

chatForm.addEventListener("submit", (event) => {
    event.preventDefault();
    sendQuestion(messageInput.value);
});

// Suggested questions are sent through the same Flask route.
document.querySelectorAll(".suggestion").forEach((button) => {
    button.addEventListener("click", () => {
        sendQuestion(button.dataset.question);
    });
});
