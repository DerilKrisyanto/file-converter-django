document.addEventListener("DOMContentLoaded", function () {

    const conversionType = document.getElementById("conversionType");
    const fileInput = document.getElementById("fileInput");
    const dropzone = document.getElementById("dropzone");
    const convertBtn = document.getElementById("convertBtn");
    const downloadBtn = document.getElementById("downloadBtn");
    const processAnother = document.getElementById("processAnother");

    let selectedFile = null;
    let sessionId = null;
    let files = [];

    function showState(name) {
        document.querySelectorAll(".state").forEach(s => s.classList.remove("active"));
        document.querySelector(".state-" + name).classList.add("active");
    }

    function getAcceptedExtensions(type) {
        const map = {
            jpg_to_pdf: ".jpg,.jpeg,.png",
            word_to_pdf: ".doc,.docx",
            excel_to_pdf: ".xls,.xlsx,.csv",
            ppt_to_pdf: ".ppt,.pptx",
            pdf_to_jpg: ".pdf",
            pdf_to_word: ".pdf",
            pdf_to_excel: ".pdf",
            pdf_to_ppt: ".pdf"
        };
        return map[type] || "";
    }

    function validateReady() {
        if (selectedFile && conversionType.value) {
            convertBtn.style.display = "block";
        } else {
            convertBtn.style.display = "none";
        }
    }

    conversionType.addEventListener("change", function () {
        fileInput.setAttribute("accept", getAcceptedExtensions(this.value));
        validateReady();
    });

    dropzone.addEventListener("click", () => fileInput.click());

    fileInput.addEventListener("change", function () {
        if (fileInput.files.length) {
            selectedFile = fileInput.files[0];
        }
        validateReady();
    });

    convertBtn.addEventListener("click", async function () {

        if (!selectedFile || !conversionType.value) {
            alert("Please select conversion type and file.");
            return;
        }

        showState("processing");

        const formData = new FormData();
        formData.append("file", selectedFile);
        formData.append("conversion_type", conversionType.value);

        try {
            const res = await fetch("/cv/process/", {
                method: "POST",
                body: formData
            });

            const data = await res.json();

            if (!data.success) {
                showState("idle");
                alert("Conversion failed: " + (data.error || "Unknown error"));
                return;
            }

            sessionId = data.session_id;
            files = data.files;

            showState("result");

        } catch (err) {
            showState("idle");
            alert("Server error occurred.");
        }
    });

    downloadBtn.addEventListener("click", function () {

        if (!files.length) return;

        files.forEach(f => {
            window.open(`/cv/file/${f}`, "_blank");
        });

        setTimeout(() => cleanup(), 4000);
    });

    processAnother.addEventListener("click", cleanup);

    async function cleanup() {

        if (!sessionId) {
            location.reload();
            return;
        }

        await fetch("/cv/cleanup/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ session_id: sessionId })
        });

        location.reload();
    }

});
