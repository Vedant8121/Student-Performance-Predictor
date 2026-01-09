document.getElementById("predictionForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    // 1. Get values (Only 2 inputs now)
    const data = {
        hours_studied: parseFloat(document.getElementById("hours").value),
        previous_scores: parseFloat(document.getElementById("scores").value)
    };

    // 2. Send data to Backend
    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        // 3. Display Result
        document.getElementById("scoreValue").innerText = result.prediction;
        document.getElementById("result").classList.remove("hidden");

    } catch (error) {
        console.error("Error:", error);
        alert("Something went wrong! Check console.");
    }
});