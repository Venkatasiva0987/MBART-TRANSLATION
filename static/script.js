document.getElementById("translateBtn").addEventListener("click", async () => {
    const inputText = document.getElementById("inputText").value.trim();
    const sourceLang = document.getElementById("sourceLang").value;
    const targetLang = document.getElementById("targetLang").value;
    const translatedText = document.getElementById("translatedText");
    const processingTime = document.getElementById("processingTime");
  
    if (!inputText) {
      translatedText.innerText = "Please enter some text to translate.";
      return;
    }
  
    try {
      translatedText.innerText = "Translating...";
      processingTime.innerText = "";
  
      const response = await fetch("/translate", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          text: inputText,
          source: sourceLang,
          target: targetLang
        })
      });
  
      const data = await response.json();
  
      if (data.error) {
        translatedText.innerText = data.error;
      } else {
        translatedText.innerText = data.translation;
        processingTime.innerText = `⏱️ Processed in ${data.processingTime} seconds`;
      }
  
    } catch (error) {
      translatedText.innerText = "Translation failed. Try again later.";
      console.error(error);
    }
  });
  