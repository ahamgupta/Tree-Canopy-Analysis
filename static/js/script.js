document.addEventListener("DOMContentLoaded", function () {

    const imageInput = document.getElementById("imageInput");
    const imagePreview = document.getElementById("imagePreview");
    const analyzeBtn = document.getElementById("analyzeBtn");

    const treeCount = document.getElementById("treeCount");
    const canopyDensity = document.getElementById("canopyDensity");
    const analysisStatus = document.getElementById("analysisStatus");
    const statusMessage = document.getElementById("statusMessage");

    let selectedFile = null;

    console.log("Tree Canopy JavaScript Loaded!");
console.log("Checking HTML Elements:");

console.log("imageInput:", imageInput);
console.log("imagePreview:", imagePreview);
console.log("analyzeBtn:", analyzeBtn);
console.log("treeCount:", treeCount);
console.log("canopyDensity:", canopyDensity);
console.log("analysisStatus:", analysisStatus);
console.log("statusMessage:", statusMessage);

    // Image Selection
    imageInput.addEventListener("change", function () {

        const file = this.files[0];

        if (!file) return;

        if (!file.type.startsWith("image/")) {
            alert("Please select a valid image!");
            return;
        }

        selectedFile = file;

        imagePreview.src = URL.createObjectURL(file);
        imagePreview.style.display = "block";

        analyzeBtn.disabled = false;

        statusMessage.textContent = "Image selected successfully!";

        treeCount.textContent = "--";
        canopyDensity.textContent = "--%";
        analysisStatus.textContent = "Waiting...";

        console.log("Image Selected:", file.name);

    });


    // Analyze Image
    analyzeBtn.addEventListener("click", async function () {

        console.log("Analyze Button Clicked!");

        if (!selectedFile) {
            alert("Please select an image first!");
            return;
        }

        const formData = new FormData();

        formData.append("image", selectedFile);

        analyzeBtn.disabled = true;
        analyzeBtn.textContent = "Analyzing...";

        statusMessage.textContent = "Analyzing Image...";
        analysisStatus.textContent = "Processing...";

        try {

            console.log("Sending Image to Flask...");

            const response = await fetch("/upload", {
                method: "POST",
                body: formData
            });

            const data = await response.json();

            console.log("Server Response:", data);

            if (!response.ok) {
                throw new Error(data.error || "Analysis Failed");
            }

            treeCount.textContent = data.total_trees;

            canopyDensity.textContent =
                data.canopy_density + "%";

            analysisStatus.textContent = "Completed";

            statusMessage.textContent =
                "Tree Analysis Completed Successfully!";

            imagePreview.src = data.image_url + "?t=" + Date.now();

        }

        catch (error) {

            console.error("Analysis Error:", error);

            statusMessage.textContent =
                "Error: " + error.message;

            analysisStatus.textContent = "Failed";

        }

        finally {

            analyzeBtn.disabled = false;
            analyzeBtn.textContent = "Analyze Image";

        }

    });

});