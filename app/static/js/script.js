async function sendMessage(){
  const msgInput = document.getElementById("message");
  const replyBox = document.getElementById("reply");
  const msg = msgInput.value.trim();
  
  if (!msg) return;

  // Show a loading indicator
  replyBox.innerHTML = "<em>Thinking...</em>";

  try {
      const response = await fetch("/chat",{
          method:"POST",
          headers:{
              "Content-Type":"application/json"
          },
          body: JSON.stringify({message:msg})
      });

      const data = await response.json();
      
      // If error occurs or fallback
      if (data.reply) {
          replyBox.innerText = data.reply;
      } else if (data.response) {
          // Fallback if backend returns 'response'
          replyBox.innerText = data.response;
      } else {
          replyBox.innerText = "Error capturing response.";
      }
      msgInput.value = "";
  } catch (error) {
      replyBox.innerText = "Failed to communicate with API.";
      console.error(error);
  }
}

// Allow Enter key to submit
document.addEventListener("DOMContentLoaded", () => {
  const msgInput = document.getElementById("message");
  if (msgInput) {
      msgInput.addEventListener("keypress", function(e) {
          if (e.key === "Enter") {
              sendMessage();
          }
      });
  }
});
