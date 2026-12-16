
const form = document.getElementById("productForm");
const productsTable = document.getElementById("products");
const message = document.getElementById("message");

async function loadProducts() {
    try {
        const response = await fetch("/api/products");

        if (!response.ok) {
            throw new Error("Failed to load products");
        }

        const products = await response.json();

        productsTable.innerHTML = "";

        products.forEach(product => {
            const row = document.createElement("tr");

            const values = [
                product.name,
                product.sku,
                product.price.toLocaleString() + " RWF",
                product.quantity
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            const actionCell = document.createElement("td");
            const deleteButton = document.createElement("button");

            deleteButton.textContent = "Delete";

            deleteButton.onclick = () => {
                deleteProduct(product.id);
            };

            actionCell.appendChild(deleteButton);
            row.appendChild(actionCell);

            productsTable.appendChild(row);
        });

    } catch (error) {
        message.textContent = error.message;
    }
}

form.addEventListener("submit", async function(event) {
    event.preventDefault();

    const data = new FormData(form);

    const product = {
        name: data.get("name").trim(),
        sku: data.get("sku").trim(),
        price: Number(data.get("price")),
        quantity: Number(data.get("quantity"))
    };

    try {
        const response = await fetch("/api/products", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(product)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Product creation failed");
        }

        message.textContent = "Product added successfully!";

        form.reset();

        loadProducts();

    } catch (error) {
        message.textContent = error.message;
    }
});

async function deleteProduct(id) {

    if (!confirm("Are you sure you want to delete this product?")) {
        return;
    }

    const response = await fetch(`/api/products/${id}`, {
        method: "DELETE"
    });

    if (response.ok) {
        loadProducts();
        message.textContent = "Product deleted successfully!";
    } else {
        message.textContent = "Unable to delete product.";
    }
}

loadProducts();
