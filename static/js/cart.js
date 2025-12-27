let cart = JSON.parse(localStorage.getItem("cart")) || [];
updateCartCount();
renderCart();

function addToCart(name, price) {
    cart.push({name, price});
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCartCount();
    renderCart();
}

function updateCartCount() {
    const countElement = document.getElementById("cart-count");
    countElement.innerText = cart.length;
}

function toggleCart() {
    const menu = document.getElementById("cart-menu");
    menu.style.display = menu.style.display === "block" ? "none" : "block";
}

function removeFromCart(index) {
    cart.splice(index, 1);
    localStorage.setItem("cart", JSON.stringify(cart));
    updateCartCount();
    renderCart();
}

function renderCart() {
    const itemsContainer = document.getElementById("cart-items");
    const totalElement = document.getElementById("cart-total");

    itemsContainer.innerHTML = '';
    let total = 0;

    if(cart.length === 0){
        itemsContainer.innerHTML = '<li class="empty-cart">Корзина пуста</li>';
    } else {
        cart.forEach((item, index) => {
            total += item.price;
            const li = document.createElement('li');
            li.innerHTML = `${item.name} - ${item.price} грн <button onclick="removeFromCart(${index})">Удалить</button>`;
            itemsContainer.appendChild(li);
        });
    }

    totalElement.innerText = `Итого: ${total} грн`;
}
