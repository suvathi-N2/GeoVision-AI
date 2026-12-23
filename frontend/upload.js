
async function uploadImage() {

    let file = document.getElementById("imageInput").files[0];

    let preview = document.getElementById("preview");
    let message = document.getElementById("message");

    preview.innerHTML = "";
    message.innerHTML = "";

    if (!file) {
        message.innerHTML = "Please select an image!";
        message.style.color = "red";
        return;
    }

    let allowedTypes = ["image/jpeg", "image/png"];

    if (!allowedTypes.includes(file.type)) {
        message.innerHTML = "Only JPG and PNG images allowed!";
        message.style.color = "red";
        return;
    }

    if (file.size > 10 * 1024 * 1024) {
        message.innerHTML = "Image size must be below 10 MB!";
        message.style.color = "red";
        return;
    }

    // Show image preview
    let reader = new FileReader();

    reader.onload = function(event) {
        let img = document.createElement("img");
        img.src = event.target.result;
        preview.appendChild(img);
    };

    reader.readAsDataURL(file);

    // Send image to Flask backend
    let formData = new FormData();
    formData.append("image", file);

    message.innerHTML = "Uploading image...";
    message.style.color = "blue";

    try {

        let response = await fetch("http://127.0.0.1:5000/upload", {
            method: "POST",
            body: formData
        });

        let result = await response.json();

        message.innerHTML = result.message;
        message.style.color = response.ok ? "green" : "red";

    } catch (error) {

        message.innerHTML = "Backend connection failed!";
        message.style.color = "red";

    }
}


function removeImage() {

    document.getElementById("imageInput").value = "";

    document.getElementById("preview").innerHTML = "";

    document.getElementById("message").innerHTML =
        "Image removed successfully!";

    document.getElementById("message").style.color = "green";
}
