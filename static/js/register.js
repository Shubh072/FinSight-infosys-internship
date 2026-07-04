document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("register-form");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const payload = {
      first_name: document.getElementById("first-name-input").value.trim(),
      last_name: document.getElementById("last-name-input").value.trim(),
      email: document.getElementById("reg-email-input").value.trim(),
      password: document.getElementById("reg-password-input").value,
      phone: document.getElementById("phone-input")?.value.trim() || null,
    };

    // Clear errors
    document.getElementById("reg-email-error").textContent = "";
    document.getElementById("reg-password-error").textContent = "";

    if (!payload.email) {
      document.getElementById("reg-email-error").textContent = "Email is required.";
      return;
    }
    if (payload.password.length < 8) {
      document.getElementById("reg-password-error").textContent =
        "Password must be at least 8 characters.";
      return;
    }

    try {
      const res = await fetch("/api/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();

      if (data.success) {
        alert("Registration successful! Please login.");
        window.location.href = "/";
      } else {
        document.getElementById("reg-email-error").textContent =
          data.message || "Registration failed.";
      }
    } catch (err) {
      alert("Network error. Please try again.");
    }
  });
});
