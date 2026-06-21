javascript
console.log("JS подключен успешно!");

document.addEventListener("DOMContentLoaded", function () {

    console.log("DOM загружен успешно!");

    const modal = document.getElementById("modal");

    const openModalBtn =
        document.getElementById("openModal");

    const closeModalBtn =
        document.getElementById("closeModal");

    const sendRequestBtn =
        document.getElementById("sendRequest");

    if (openModalBtn) {

        openModalBtn.addEventListener("click", function () {

            console.log("Открываем модальное окно");

            modal.style.display = "flex";

        });

    }

    if (closeModalBtn) {

        closeModalBtn.addEventListener("click", function () {

            console.log("Закрываем модальное окно");

            modal.style.display = "none";

        });

    }

    if (sendRequestBtn) {

        sendRequestBtn.addEventListener("click", function () {

            const name =
                document.getElementById("clientName").value;

            const phone =
                document.getElementById("clientPhone").value;

            const email =
                document.getElementById("clientEmail").value;

            const comment =
                document.getElementById("clientComment").value;

            if (!name || !phone) {

                alert(
                    "Пожалуйста, заполните имя и телефон"
                );

                return;
            }

            console.log("Новая заявка:");

            console.log({
                name,
                phone,
                email,
                comment
            });

            alert("Заявка отправлена!");

            modal.style.display = "none";

            document.getElementById("clientName").value = "";
            document.getElementById("clientPhone").value = "";
            document.getElementById("clientEmail").value = "";
            document.getElementById("clientComment").value = "";

        });

    }

    modal.addEventListener("click", function (e) {

        if (e.target === modal) {

            modal.style.display = "none";

        }

    });

});

