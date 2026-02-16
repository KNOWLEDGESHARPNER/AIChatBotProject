async function sendMessage() {
    const userInput = document.getElementById('userInput').value;
    const chatbox = document.getElementById('chatbox');

    chatbox.innerHTML += `<p><b>You:</b> ${userInput}</p>`;

    const formData = new FormData();
    formData.append('message', userInput);

    const response = await fetch('/chat/', {
        method: 'POST',
        body: formData
    });
    const data = await response.json();
    chatbox.innerHTML += `<p><b>AI:</b> ${data.reply}</p>`;
    document.getElementById('userInput').value = '';
} 
