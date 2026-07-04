document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("login-form");
  const toggleBtn = document.getElementById("password-toggle-btn");
  const pwInput = document.getElementById("password-input");
  let pwVisible = false;

  // Password toggle
  toggleBtn.addEventListener("click", () => {
    pwVisible = !pwVisible;
    pwInput.type = pwVisible ? "text" : "password";
    toggleBtn.textContent = pwVisible ? "HIDE" : "SHOW";
  });

  // Login submit
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = document.getElementById("email-input").value.trim();
    const password = pwInput.value;
    const remember = document.getElementById("remember-me").checked;

    // Clear errors
    document.getElementById("email-error").textContent = "";
    document.getElementById("password-error").textContent = "";

    if (!email) {
      document.getElementById("email-error").textContent = "Please enter your email.";
      return;
    }
    if (!password) {
      document.getElementById("password-error").textContent = "Please enter your password.";
      return;
    }

    try {
      const res = await fetch("/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      const data = await res.json();

      if (data.success) {
        window.location.href = "/dashboard";
      } else {
        document.getElementById("password-error").textContent =
          data.message || "Invalid credentials.";
      }
    } catch (err) {
      alert("Network error. Please try again.");
    }
  });
});
