const prediction = document.getElementById("prediction");

function setLight() {
    document.body.classList.remove("dark");
}

function setDark() {
    document.body.classList.add("dark");
}

function detectHate() {
    const text = document.getElementById("inputText").value.trim();

    if (!text) {
        alert("Please enter some text");
        return;
    }

    document.getElementById("loader").style.display = "block";
    document.getElementById("resultCard").style.display = "none";

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Server error");
        }
        return response.json();
    })
    .then(data => {
        document.getElementById("loader").style.display = "none";
        document.getElementById("resultCard").style.display = "block";

        prediction.innerText = data.prediction || "Unknown";
    })
    .catch(error => {
        document.getElementById("loader").style.display = "none";
        alert("Server error. Check Flask terminal.");
        console.error(error);
    });
}

function clearText() {
    document.getElementById("inputText").value = "";
    document.getElementById("resultCard").style.display = "none";
}
