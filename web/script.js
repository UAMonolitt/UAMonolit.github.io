const testButton = document.querySelector("#test-button");
const resultText = document.querySelector("#result");

testButton.addEventListener("click", async () => {
    const response = await fetch("/api/test");
    if (response){
        console.log(response);
        const responseBody = await response.json();
        resultText.textContent = responseBody["msg"];
        console.log(responseBody);
    }
});