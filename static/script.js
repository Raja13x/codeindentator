function copyCode(){
    let code = document.getElementById("output").innerText;
    navigator.clipboard.writeText(code);
    alert("Copied to clipboard!");
}