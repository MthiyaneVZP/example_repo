function swapDigits() {
    const input = document.getElementById("number").value.trim();

    if (input.length !== 3 || isNaN(input)) {
        document.getElementById("result").textContent = "Please enter a valid 3-digit number.";
        return;
    }

    // Convert string to array of digits
    let digits = input.split("");

    // Use a for loop to swap the second (index 1) and last (index 2) digits
    let temp;
    for (let i = 0; i < 1; i++) {
        temp = digits[1];
        digits[1] = digits[2];
        digits[2] = temp;
    }

    const swapped = digits.join("");

    document.getElementById("result").innerHTML =
        `Original number: <strong>${input}</strong><br>` +
        `Swapped number (2nd & last digit): <strong>${swapped}</strong>`;
}
