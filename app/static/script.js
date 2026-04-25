const chatBox = document.getElementById("chatBox");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const clearBtn = document.getElementById("clearBtn");

function addMessage(content, type) {
    const div = document.createElement("div");
    div.className = `message ${type}`;
    div.textContent = content;
    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function loadHistory() {
    try {
        const response = await fetch("/api/history");
        const history = await response.json();

        if (Array.isArray(history) && history.length > 0) {
            chatBox.innerHTML = "";

            history.forEach(item => {
                const type = item.role === "Usuário" ? "user" : "bot";
                addMessage(item.content, type);
            });
        }
    } catch {
        console.warn("Não foi possível carregar histórico.");
    }
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) {
        return;
    }

    addMessage(message, "user");
    messageInput.value = "";

    const loadingMessage = "Pensando...";
    addMessage(loadingMessage, "bot");

    const submitButton = chatForm.querySelector("button");
    submitButton.disabled = true;

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();

        chatBox.lastChild.remove();

        if (!response.ok) {
            addMessage(data.error || "Erro ao gerar resposta.", "error");
            return;
        }

        addMessage(data.answer, "bot");

    } catch (error) {
        chatBox.lastChild.remove();
        addMessage("Erro de comunicação com o servidor.", "error");
    } finally {
        submitButton.disabled = false;
        messageInput.focus();
    }
});

clearBtn.addEventListener("click", async () => {
    const confirmar = confirm("Deseja limpar o histórico da conversa?");

    if (!confirmar) {
        return;
    }

    await fetch("/api/history", { method: "DELETE" });

    chatBox.innerHTML = "";
    addMessage("Histórico limpo. Pode começar uma nova conversa.", "bot");
});

messageInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});

loadHistory();
