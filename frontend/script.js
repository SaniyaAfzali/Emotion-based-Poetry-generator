// Function to navigate between pages
function navigate(page) {
    window.location.href = page;
}

// Store input type and navigate accordingly
function selectInputType(type) {
    localStorage.setItem('inputType', type); // Save selected input type

    if (type === "Text") {
        navigate("text-input.html");  // Navigate to text input page
    } else if (type === "Speech") {
        navigate("speech-input.html");  // Navigate to speech input page
    }
    else if(type=="Camera")
    {
        navigate("camera.html");
    }
}

// Handle text input submission and navigate to language selection
function submitText() {
    const text = document.getElementById("userText").value.trim();
    if (text === "") {
        alert("Please enter some text.");
        return;
    }
    localStorage.setItem('userInputText', text);
    navigate("language.html"); // Proceed to language selection
}

// Handle speech input submission and navigate to language selection
function submitSpeech(speechText) {
    if (!speechText || speechText.trim() === "") {
        alert("No speech detected. Please try again.");
        return;
    }
    localStorage.setItem('userInputSpeech', speechText);
    navigate("language.html"); // Proceed to language selection
}

// Store selected language and navigate to poetry display page
function selectLanguage(language) {
    localStorage.setItem('selectedLanguage', language);
    navigate("poetry.html");
}

// Fetch and display generated poetry when poetry.html loads
window.onload = function () {
    if (window.location.pathname.includes('poetry.html')) {
        const language = localStorage.getItem('selectedLanguage');
        const inputType = localStorage.getItem('inputType');
        const userText = localStorage.getItem('userInputText') || "";
        const userSpeech = localStorage.getItem('userInputSpeech') || "";
        const detectedEmotion = localStorage.getItem('detectedEmotion') || "neutral"; // Default to neutral
        const poetryContainer = document.getElementById('poetry-container');

        if (!language) {
            poetryContainer.innerText = "Error: No language selected.";
            return;
        }

        let userInput = inputType === "Text" ? userText : userSpeech;

        console.log("Sending request to backend:", {
            emotion: detectedEmotion,
            language: language
        });

        // Fetch poetry from the backend
        fetch('http://127.0.0.1:5000/generate_poetry_text', { // Ensure correct backend URL
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ emotion: detectedEmotion, language: language })
        })
        .then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => {
            console.log("Backend response:", data);
            poetryContainer.innerText = data.poem || "Failed to generate poetry. Try again.";
        })
        .catch(error => {
            console.error("Error fetching poetry:", error);
            poetryContainer.innerText = "Error generating poetry. Please try again.";
        });
    }
};

