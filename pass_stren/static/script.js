function checkPassword() {
    let password = document.getElementById("password").value;

    fetch("/check", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ password: password })
    })
    .then(res => res.json())
    .then(data => {
        let strengthDiv = document.getElementById("strength");
        let feedbackList = document.getElementById("feedback");

        strengthDiv.innerHTML = "Strength: " + data.strength;
        strengthDiv.className = data.strength.toLowerCase();

        feedbackList.innerHTML = "";
        data.feedback.forEach(item => {
            let li = document.createElement("li");
            li.textContent = item;
            feedbackList.appendChild(li);
        });
    });
}
function handleEnter(event) {
    if (event.key === "Enter") {
        checkPassword();
    }
}