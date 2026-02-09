// ----------------------
// Config
// ----------------------
const API_BASE = "http://127.0.0.1:8000"; // URL backend
const TOKEN_KEY = "zando_token";
let TOKEN = null;

// ----------------------
// Token management
// ----------------------
function saveToken(token) {
    TOKEN = token;
    localStorage.setItem(TOKEN_KEY, token);
}

function loadToken() {
    TOKEN = localStorage.getItem(TOKEN_KEY);
    if (!TOKEN) {
        window.location.href = "index.html"; // redirige si pas logué
    }
}

// ----------------------
// Auth
// ----------------------
async function register() {
    const payload = {
        nom: document.getElementById("register-nom").value,
        prenom: document.getElementById("register-prenom").value,
        email: document.getElementById("register-email").value,
        password: document.getElementById("register-password").value
    };
    const res = await fetch(`${API_BASE}/auth/register`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (res.ok) {
        saveToken(data.access_token);
        await handleLoginRedirect();
    } else {
        alert(data.detail || "Erreur inscription");
    }
}

async function login() {
    const payload = {
        email: document.getElementById("login-email").value,
        password: document.getElementById("login-password").value
    };
    const res = await fetch(`${API_BASE}/auth/login`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (res.ok) {
        saveToken(data.access_token);
        await handleLoginRedirect();
    } else {
        alert(data.detail || "Erreur login");
    }
}

// ----------------------
// Vérifier onboarding
// ----------------------
async function handleLoginRedirect() {
    loadToken();
    const res = await fetch(`${API_BASE}/me`, {
        headers: { "Authorization": `Bearer ${TOKEN}` }
    });
    const user = await res.json();
    if (!user.onboarding_done) {
        window.location.href = "interests.html";
    } else {
        window.location.href = "marketplace.html";
    }
}

async function checkOnboarding() {
    loadToken();
    const res = await fetch(`${API_BASE}/me`, {
        headers: { "Authorization": `Bearer ${TOKEN}` }
    });
    const user = await res.json();
    if (user.onboarding_done) {
        window.location.href = "marketplace.html";
    }
}

// ----------------------
// Onboarding centres d'intérêt
// ----------------------
async function saveInterests() {
    loadToken();
    const checked = Array.from(document.querySelectorAll("#interests-list input:checked"))
                         .map(input => input.value);
    const res = await fetch(`${API_BASE}/me/interests`, {
        method: "POST",
        headers: { 
            "Content-Type": "application/json",
            "Authorization": `Bearer ${TOKEN}`
        },
        body: JSON.stringify({ interests: checked })
    });
    if (res.ok) {
        window.location.href = "marketplace.html";
    } else {
        const data = await res.json();
        alert(data.detail || "Erreur sauvegarde intérêts");
    }
}

async function skipOnboarding() {
    loadToken();
    await fetch(`${API_BASE}/me/skip-onboarding`, {
        method: "POST",
        headers: { "Authorization": `Bearer ${TOKEN}` }
    });
    window.location.href = "marketplace.html";
}

// ----------------------
// Marketplace & recommandations
// ----------------------
async function initMarketplace() {
    loadToken();

    // User info
    const userRes = await fetch(`${API_BASE}/me`, {
        headers: { "Authorization": `Bearer ${TOKEN}` }
    });
    const user = await userRes.json();
    document.getElementById("dashboard-user").innerText = `Bonjour, ${user.prenom} ${user.nom}`;

    // Produits
    const prodRes = await fetch(`${API_BASE}/products`);
    const products = await prodRes.json();
    const productsDiv = document.getElementById("products");
    productsDiv.innerHTML = products.map(p => 
        `<div onclick="trackProduct(${p.id})">${p.name} (${p.category}) - ${p.price}€</div>`
    ).join("");

    // Recommandations
    const recRes = await fetch(`${API_BASE}/recommendations/auto`, {
        headers: { "Authorization": `Bearer ${TOKEN}` }
    });
    const recs = await recRes.json();
    const recDiv = document.getElementById("recommendations");
    if (recs.recommendations && recs.recommendations.length > 0) {
        recDiv.innerHTML = recs.recommendations
            .map(r => `<div onclick="trackProduct(${r.id})">${r.name} (${r.category}) - ${r.price}€</div>`)
            .join("");
    } else {
        recDiv.innerHTML = "<div>Aucune recommandation disponible</div>";
    }
}

// ----------------------
// Tracker vue produit
// ----------------------
async function trackProduct(productId) {
    loadToken();
    await fetch(`${API_BASE}/me/view-product/${productId}`, {
        method: "POST",
        headers: { "Authorization": `Bearer ${TOKEN}` }
    });
    console.log(`Produit ${productId} tracké !`);
}
