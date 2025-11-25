

function sendMessage() {
    const chatInput = document.getElementById('chat-input').value;

    if (!chatInput.trim()) {
        return false;
    }

    const chatBox = document.getElementById('chat-box');
    const messageDiv = document.createElement('div');
    messageDiv.classList.add('chat-message');
    messageDiv.textContent = chatInput;
    chatBox.appendChild(messageDiv);
    document.getElementById('chat-input').value = '';
    chatBox.scrollTop = chatBox.scrollHeight;

    // Enviar el mensaje al backend con fetch
    fetch('/usuario', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ mensaje: chatInput }), // Datos enviados como JSON
    })
        .then(response => response.json())
        .then(data => {
            console.log('Respuesta del backend:', data.mensaje);
            // Mostrar respuesta en el chat
            const responseDiv = document.createElement('div');
            responseDiv.classList.add('chat-response');
            responseDiv.textContent = data.mensaje;
            chatBox.appendChild(responseDiv);
            chatBox.scrollTop = chatBox.scrollHeight;
        })
        .catch(error => {
            console.error('Error:', error);
        });

    return false; // Evita que el formulario recargue la página
}
