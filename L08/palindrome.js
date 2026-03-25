function checkPalindrome() {
    const input = document.getElementById("word").value.trim().toLowerCase();

    if (input === "") {
        document.getElementById("result").textContent = "Please enter a word.";
        return;
    }

    // Reverse the string using a for loop
    let reversed = "";
    for (let i = input.length - 1; i >= 0; i--) {
        reversed += input[i];
    }

    // Check if palindrome
    if (input === reversed) {
        document.getElementById("result").innerHTML =
            `Original word: <strong>${input}</strong><br>` +
            `Reversed word: <strong>${reversed}</strong><br>` +
            `<strong>${input}</strong> is a palindrome!`;
    } else {
        document.getElementById("result").innerHTML =
            `Original word: <strong>${input}</strong><br>` +
            `Reversed word: <strong>${reversed}</strong><br>` +
            `<strong>${input}</strong> is not a palindrome.`;
    }
}
