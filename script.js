// Sample product data for the front-end demonstration.
const products = [
  { id: 1, name: "Rice (5 kg)", price: 300 },
  { id: 2, name: "Milk (1 litre)", price: 60 },
  { id: 3, name: "Apples (1 kg)", price: 120 },
  { id: 4, name: "Tomatoes (1 kg)", price: 40 },
  { id: 5, name: "Cooking Oil (1 litre)", price: 150 }
];

let cart = [];

function displayProducts(list = products) {
  const productList = document.getElementById("productList");
  productList.innerHTML = "";
  list.forEach(product => {
    const card = document.createElement("article");
    card.className = "product";
    card.innerHTML = `
      <h3>${product.name}</h3>
      <p class="price">₹${product.price.toFixed(2)}</p>
      <button onclick="addToCart(${product.id})">Add to Cart</button>
    `;
    productList.appendChild(card);
  });
}

function addToCart(productId) {
  const product = products.find(item => item.id === productId);
  const existing = cart.find(item => item.id === productId);
  if (existing) existing.quantity += 1;
  else cart.push({ ...product, quantity: 1 });
  displayCart();
}

function displayCart() {
  const cartItems = document.getElementById("cartItems");
  cartItems.innerHTML = "";
  cart.forEach(item => {
    const li = document.createElement("li");
    li.textContent = `${item.name} × ${item.quantity} = ₹${(item.price * item.quantity).toFixed(2)}`;
    cartItems.appendChild(li);
  });
  const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
  document.getElementById("cartTotal").textContent = total.toFixed(2);
}

function searchProducts() {
  const query = document.getElementById("searchInput").value.toLowerCase();
  const filtered = products.filter(item => item.name.toLowerCase().includes(query));
  displayProducts(filtered);
}
function clearSearch() {
  document.getElementById("searchInput").value = "";
  displayProducts();
}
function placeOrder() {
  const message = document.getElementById("message");
  if (cart.length === 0) {
    message.textContent = "Your cart is empty.";
    return;
  }
  message.textContent = "Demo order placed! Connect the backend to save real orders.";
  cart = [];
  displayCart();
}

document.getElementById("searchInput").addEventListener("input", searchProducts);
displayProducts();
