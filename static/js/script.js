document.addEventListener("DOMContentLoaded", function () {

    const questionInput = document.querySelector("input[name='query']");
    const searchButton = document.querySelector("form button");

    if (questionInput) {

        questionInput.focus();

        questionInput.addEventListener("keypress", function (event) {

            if (event.key === "Enter") {

                event.preventDefault();

                searchButton.click();

            }

        });

    }

});