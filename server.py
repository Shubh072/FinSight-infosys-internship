"""
Equinox Financial – Premium Desktop Login Screen
Built with CustomTkinter
"""
import customtkinter as ctk
from tkinter import messagebox
import re
import threading


# ═══════════════════════════════════════════════════════════════════════
# Appearance
# ═══════════════════════════════════════════════════════════════════════
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# ═══════════════════════════════════════════════════════════════════════
# Color palette  (spec-matched)
# ═══════════════════════════════════════════════════════════════════════
C = {
    "primary":       "#2563EB",
    "primary_hover": "#1D4ED8",
    "primary_dark":  "#1E3A8A",
    "left_bg":       "#EFF6FF",
    "right_bg":      "#FFFFFF",
    "card_bg":       "#FFFFFF",
    "text_dark":     "#1E293B",
    "text_sec":      "#64748B",
    "text_light":    "#94A3B8",
    "border":        "#CBD5E1",
    "border_light":  "#E2E8F0",
    "success":       "#22C55E",
    "error":         "#EF4444",
    "feature_box":   "#DBEAFE",
    "shadow":        "#E2E8F0",
}


# ═══════════════════════════════════════════════════════════════════════
# Application
# ═══════════════════════════════════════════════════════════════════════
class LoginApp(ctk.CTk):
    """Premium desktop login window for Equinox Financial."""

    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Login | Equinox Financial")
        self.geometry("1200x700")
        self.minsize(1000, 600)
        self.configure(fg_color=C["right_bg"])

        # State
        self._pw_visible = False

        # Graceful close handler
        self.protocol("WM_DELETE_WINDOW", self._on_close)

        # Center & hide for fade-in
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"1200x700+{(sw - 1200) // 2}+{(sh - 700) // 2}")
        self.attributes("-alpha", 0.0)

        # Build UI
        self._build_left()
        self._build_right()

        # Fade-in animation
        self._fade_in()

    # ───────────────────── animation ─────────────────────
    def _fade_in(self, alpha=0.0):
        if alpha < 1.0:
            self.attributes("-alpha", alpha)
            self.after(12, self._fade_in, min(alpha + 0.04, 1.0))

    # ═════════════════════════════════════════════════════
    #  LEFT PANEL  (40 %)  –  Branding
    # ═════════════════════════════════════════════════════
    def _build_left(self):
        left = ctk.CTkFrame(self, fg_color=C["left_bg"], width=480, corner_radius=0)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        # ── Brand ──
        brand = ctk.CTkFrame(left, fg_color="transparent")
        brand.pack(fill="x", padx=40, pady=(36, 0))

        ctk.CTkLabel(
            brand, text="\u2696",  # scales icon
            font=("Segoe UI", 28), text_color=C["primary"],
        ).pack(side="left")
        ctk.CTkLabel(
            brand, text="  Equinox Financial",
            font=("Segoe UI", 18, "bold"), text_color=C["primary"],
        ).pack(side="left")

        # ── Financial feature grid ──
        grid_wrap = ctk.CTkFrame(left, fg_color="transparent")
        grid_wrap.pack(expand=True, fill="both", padx=50)

        features = [
            ("\U0001F4B0", "Savings"),
            ("\U0001F4C8", "Investments"),
            ("\U0001F4CA", "Analytics"),
            ("\U0001F4B3", "Cards"),
            ("\U0001F512", "Security"),
            ("\U0001F4B5", "Wallet"),
        ]

        for idx, (icon, label) in enumerate(features):
            r, c_ = divmod(idx, 2)
            box = ctk.CTkFrame(grid_wrap, fg_color=C["feature_box"], corner_radius=14, height=88)
            box.grid(row=r, column=c_, padx=8, pady=8, sticky="nsew")
            grid_wrap.grid_rowconfigure(r, weight=1)
            grid_wrap.grid_columnconfigure(c_, weight=1)

            ctk.CTkLabel(box, text=icon, font=("Segoe UI", 26)).pack(pady=(14, 2))
            ctk.CTkLabel(
                box, text=label,
                font=("Segoe UI", 12, "bold"), text_color=C["text_sec"],
            ).pack()

        # ── Bottom description ──
        desc = ctk.CTkFrame(left, fg_color="transparent")
        desc.pack(fill="x", padx=40, pady=(0, 40))

        ctk.CTkLabel(
            desc, text="Financial Management\nSystem",
            font=("Segoe UI", 24, "bold"), text_color=C["text_dark"],
            justify="left",
        ).pack(anchor="w")

        ctk.CTkLabel(
            desc,
            text="Manage your finances securely and efficiently\nwith a smart financial management platform.",
            font=("Segoe UI", 12), text_color=C["text_sec"], justify="left",
        ).pack(anchor="w", pady=(10, 0))

    # ═════════════════════════════════════════════════════
    #  RIGHT PANEL  (60 %)  –  Login card
    # ═════════════════════════════════════════════════════
    def _build_right(self):
        right = ctk.CTkFrame(self, fg_color=C["right_bg"], corner_radius=0)
        right.pack(side="right", expand=True, fill="both")

        # ── Card (simulated shadow) ──
        shadow = ctk.CTkFrame(right, fg_color=C["shadow"], corner_radius=20, width=432, height=540)
        shadow.place(relx=0.5, rely=0.5, anchor="center")

        card = ctk.CTkFrame(right, fg_color=C["card_bg"], corner_radius=20, width=424, height=534)
        card.place(relx=0.5, rely=0.497, anchor="center")

        # Inner content wrapper
        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=44, pady=36)

        # ── Header ──
        ctk.CTkLabel(
            inner, text="Welcome Back",
            font=("Segoe UI", 28, "bold"), text_color=C["text_dark"],
        ).pack(anchor="w")
        ctk.CTkLabel(
            inner, text="Sign in to continue managing your finances.",
            font=("Segoe UI", 14), text_color=C["text_sec"],
        ).pack(anchor="w", pady=(4, 0))

        ctk.CTkFrame(inner, fg_color="transparent", height=22).pack()

        # ── Email field ──
        ctk.CTkLabel(
            inner, text="Email Address",
            font=("Segoe UI", 13, "bold"), text_color=C["text_sec"],
        ).pack(anchor="w", pady=(0, 6))

        email_border = ctk.CTkFrame(inner, fg_color=C["border"], corner_radius=10, height=46)
        email_border.pack(fill="x", pady=(0, 2))
        email_border.pack_propagate(False)

        email_inner = ctk.CTkFrame(email_border, fg_color=C["card_bg"], corner_radius=8)
        email_inner.pack(fill="both", expand=True, padx=2, pady=2)

        ctk.CTkLabel(
            email_inner, text=" \u2709",
            font=("Segoe UI", 14), text_color=C["text_light"], width=28,
        ).pack(side="left", padx=(8, 0))

        self.email_entry = ctk.CTkEntry(
            email_inner, font=("Segoe UI", 14),
            placeholder_text="Enter your email",
            border_width=0, fg_color=C["card_bg"],
            text_color=C["text_dark"],
            placeholder_text_color=C["text_light"],
            height=38, corner_radius=6,
        )
        self.email_entry.pack(side="left", fill="x", expand=True, padx=(4, 10))

        self._email_border = email_border
        self.email_entry.bind("<FocusIn>", lambda e: self._set_border(email_border, C["primary"]))
        self.email_entry.bind("<FocusOut>", lambda e: self._validate_email())

        # Email error label
        self._email_err = ctk.CTkLabel(
            inner, text="", font=("Segoe UI", 11),
            text_color=C["error"], anchor="w",
        )
        self._email_err.pack(anchor="w", pady=(0, 8))

        # ── Password field ──
        ctk.CTkLabel(
            inner, text="Password",
            font=("Segoe UI", 13, "bold"), text_color=C["text_sec"],
        ).pack(anchor="w", pady=(6, 6))

        pw_border = ctk.CTkFrame(inner, fg_color=C["border"], corner_radius=10, height=46)
        pw_border.pack(fill="x", pady=(0, 2))
        pw_border.pack_propagate(False)

        pw_inner = ctk.CTkFrame(pw_border, fg_color=C["card_bg"], corner_radius=8)
        pw_inner.pack(fill="both", expand=True, padx=2, pady=2)

        ctk.CTkLabel(
            pw_inner, text=" \U0001F512",
            font=("Segoe UI", 12), text_color=C["text_light"], width=28,
        ).pack(side="left", padx=(8, 0))

        self.pw_entry = ctk.CTkEntry(
            pw_inner, font=("Segoe UI", 14),
            placeholder_text="Enter your password",
            show="\u2022", border_width=0,
            fg_color=C["card_bg"], text_color=C["text_dark"],
            placeholder_text_color=C["text_light"],
            height=38, corner_radius=6,
        )
        self.pw_entry.pack(side="left", fill="x", expand=True, padx=(4, 0))

        self._pw_toggle_btn = ctk.CTkLabel(
            pw_inner, text="SHOW",
            font=("Segoe UI", 10, "bold"), text_color=C["primary"],
            cursor="hand2", width=44,
        )
        self._pw_toggle_btn.pack(side="right", padx=(0, 10))
        self._pw_toggle_btn.bind("<Button-1>", self._toggle_pw)

        self._pw_border = pw_border
        self.pw_entry.bind("<FocusIn>", lambda e: self._set_border(pw_border, C["primary"]))
        self.pw_entry.bind("<FocusOut>", lambda e: self._validate_password())

        # Password error label
        self._pw_err = ctk.CTkLabel(
            inner, text="", font=("Segoe UI", 11),
            text_color=C["error"], anchor="w",
        )
        self._pw_err.pack(anchor="w", pady=(0, 6))

        # ── Remember me / Forgot password ──
        opts = ctk.CTkFrame(inner, fg_color="transparent")
        opts.pack(fill="x", pady=(8, 20))

        self.remember_var = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(
            opts, text="Remember Me", variable=self.remember_var,
            font=("Segoe UI", 12), text_color=C["text_sec"],
            fg_color=C["primary"], hover_color=C["primary_hover"],
            border_color=C["border"], corner_radius=4,
        ).pack(side="left")

        forgot = ctk.CTkLabel(
            opts, text="Forgot Password?",
            font=("Segoe UI", 12, "bold"), text_color=C["primary"],
            cursor="hand2",
        )
        forgot.pack(side="right")
        forgot.bind("<Button-1>", lambda e: ForgotPasswordWindow(self))

        # ── Login button ──
        self.login_btn = ctk.CTkButton(
            inner, text="LOGIN",
            font=("Segoe UI", 15, "bold"),
            fg_color=C["primary"], hover_color=C["primary_hover"],
            text_color="white", corner_radius=12, height=50,
            cursor="hand2", command=self._on_login,
        )
        self.login_btn.pack(fill="x", pady=(0, 18))

        # ── Divider ──
        div = ctk.CTkFrame(inner, fg_color="transparent")
        div.pack(fill="x", pady=(0, 18))
        ctk.CTkFrame(div, fg_color=C["border_light"], height=1).pack(
            side="left", expand=True, fill="x")
        ctk.CTkLabel(
            div, text="  OR  ",
            font=("Segoe UI", 11, "bold"), text_color=C["text_light"],
        ).pack(side="left")
        ctk.CTkFrame(div, fg_color=C["border_light"], height=1).pack(
            side="left", expand=True, fill="x")

        # ── Create account button ──
        ctk.CTkButton(
            inner, text="Create New Account",
            font=("Segoe UI", 14, "bold"),
            fg_color="transparent", border_width=2,
            border_color=C["primary"], text_color=C["primary"],
            hover_color="#EFF6FF", corner_radius=12, height=48,
            cursor="hand2", command=self._on_create_account,
        ).pack(fill="x")

        # ── Footer (outside card, at bottom of right panel) ──
        ctk.CTkLabel(
            right, text="\u00A9 2026 Financial Management System",
            font=("Segoe UI", 12), text_color=C["text_light"],
        ).place(relx=0.5, rely=0.96, anchor="center")

    # ═════════════════════════════════════════════════════
    #  Helpers
    # ═════════════════════════════════════════════════════
    def _set_border(self, frame, color):
        """Change the border wrapper color."""
        try:
            frame.configure(fg_color=color)
        except Exception:
            pass

    def _show_error(self, border_frame, err_label, msg):
        border_frame.configure(fg_color=C["error"])
        err_label.configure(text=msg)

    def _show_success(self, border_frame, err_label):
        border_frame.configure(fg_color=C["success"])
        err_label.configure(text="")

    def _clear_state(self, border_frame, err_label):
        border_frame.configure(fg_color=C["border"])
        err_label.configure(text="")

    # ─────────── validation ───────────
    def _validate_email(self):
        val = self.email_entry.get().strip()
        if not val:
            self._clear_state(self._email_border, self._email_err)
            return False
        if re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", val):
            self._show_success(self._email_border, self._email_err)
            return True
        self._show_error(self._email_border, self._email_err,
                         "Please enter a valid email address.")
        return False

    def _validate_password(self):
        val = self.pw_entry.get().strip()
        if not val:
            self._clear_state(self._pw_border, self._pw_err)
            return False
        if len(val) >= 8:
            self._show_success(self._pw_border, self._pw_err)
            return True
        self._show_error(self._pw_border, self._pw_err,
                         "Password must be at least 8 characters.")
        return False

    # ─────────── events ───────────
    def _toggle_pw(self, _event=None):
        self._pw_visible = not self._pw_visible
        if self._pw_visible:
            self.pw_entry.configure(show="")
            self._pw_toggle_btn.configure(text="HIDE")
        else:
            self.pw_entry.configure(show="\u2022")
            self._pw_toggle_btn.configure(text="SHOW")

    def _on_login(self):
        email_ok = self._validate_email()
        pw_ok = self._validate_password()
        if not email_ok or not pw_ok:
            return

        email = self.email_entry.get().strip()
        remember = self.remember_var.get()

        # Try real auth layer; fall back to mock when DB unavailable
        try:
            from auth.login import LoginService
            success, message = LoginService.login(email, self.pw_entry.get())
            if success:
                messagebox.showinfo(
                    "Welcome",
                    f"{message}!\nRemember Me: {'Yes' if remember else 'No'}",
                )
            else:
                messagebox.showerror("Login Failed", message)
        except Exception:
            messagebox.showinfo(
                "Login (Mock)",
                f"Mock Login Successful!\nEmail: {email}\nRemember Me: {'Yes' if remember else 'No'}",
            )

    def _on_create_account(self):
        RegisterWindow(self)

    def _on_close(self):
        """Graceful window close – destroy the app cleanly."""
        self.destroy()


# ═══════════════════════════════════════════════════════════════════════
#  Helper – build a styled input field with icon
# ═══════════════════════════════════════════════════════════════════════
def _build_field(parent, label_text, icon, placeholder, show=""):
    """Return (entry_widget, border_frame, error_label)."""
    ctk.CTkLabel(
        parent, text=label_text,
        font=("Segoe UI", 13, "bold"), text_color=C["text_sec"],
    ).pack(anchor="w", pady=(0, 4))

    border = ctk.CTkFrame(parent, fg_color=C["border"], corner_radius=10, height=44)
    border.pack(fill="x", pady=(0, 2))
    border.pack_propagate(False)

    inner = ctk.CTkFrame(border, fg_color=C["card_bg"], corner_radius=8)
    inner.pack(fill="both", expand=True, padx=2, pady=2)

    ctk.CTkLabel(
        inner, text=icon, font=("Segoe UI", 13), text_color=C["text_light"], width=26,
    ).pack(side="left", padx=(8, 0))

    entry = ctk.CTkEntry(
        inner, font=("Segoe UI", 13), placeholder_text=placeholder,
        border_width=0, fg_color=C["card_bg"], text_color=C["text_dark"],
        placeholder_text_color=C["text_light"], height=36, corner_radius=6,
    )
    if show:
        entry.configure(show=show)
    entry.pack(side="left", fill="x", expand=True, padx=(4, 10))

    err = ctk.CTkLabel(
        parent, text="", font=("Segoe UI", 11), text_color=C["error"], anchor="w",
    )
    err.pack(anchor="w", pady=(0, 6))

    return entry, border, err


# ═══════════════════════════════════════════════════════════════════════
#  Register Window
# ═══════════════════════════════════════════════════════════════════════
class RegisterWindow(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Create Account | Equinox Financial")
        self.geometry("520x680")
        self.resizable(False, False)
        self.configure(fg_color=C["right_bg"])
        self.grab_set()

        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 520) // 2
        y = (self.winfo_screenheight() - 680) // 2
        self.geometry(f"520x680+{x}+{y}")

        # Card
        card = ctk.CTkFrame(self, fg_color=C["card_bg"], corner_radius=20)
        card.pack(fill="both", expand=True, padx=24, pady=24)

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=40, pady=32)

        # Header
        ctk.CTkLabel(
            inner, text="Create Account",
            font=("Segoe UI", 26, "bold"), text_color=C["text_dark"],
        ).pack(anchor="w")
        ctk.CTkLabel(
            inner, text="Join Equinox Financial to get started.",
            font=("Segoe UI", 13), text_color=C["text_sec"],
        ).pack(anchor="w", pady=(2, 0))
        ctk.CTkFrame(inner, fg_color="transparent", height=16).pack()

        # Fields
        self.name_entry, self.name_border, self.name_err = _build_field(
            inner, "Full Name", "\U0001F464", "Enter your full name")
        self.email_entry, self.email_border, self.email_err = _build_field(
            inner, "Email Address", "\u2709", "Enter your email")
        self.pw_entry, self.pw_border, self.pw_err = _build_field(
            inner, "Password", "\U0001F512", "Create a password", show="\u2022")
        self.cp_entry, self.cp_border, self.cp_err = _build_field(
            inner, "Confirm Password", "\U0001F512", "Confirm your password", show="\u2022")

        ctk.CTkFrame(inner, fg_color="transparent", height=8).pack()

        # Register button
        ctk.CTkButton(
            inner, text="CREATE ACCOUNT",
            font=("Segoe UI", 15, "bold"),
            fg_color=C["primary"], hover_color=C["primary_hover"],
            text_color="white", corner_radius=12, height=48,
            cursor="hand2", command=self._on_register,
        ).pack(fill="x", pady=(0, 14))

        # Back to login
        back = ctk.CTkLabel(
            inner, text="\u2190  Back to Login",
            font=("Segoe UI", 12, "bold"), text_color=C["primary"], cursor="hand2",
        )
        back.pack()
        back.bind("<Button-1>", lambda e: self.destroy())

    def _on_register(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        pw = self.pw_entry.get()
        cp = self.cp_entry.get()

        # Validate
        ok = True
        if not name or len(name) < 2:
            self.name_border.configure(fg_color=C["error"])
            self.name_err.configure(text="Please enter your full name.")
            ok = False
        else:
            self.name_border.configure(fg_color=C["success"])
            self.name_err.configure(text="")

        if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", email):
            self.email_border.configure(fg_color=C["error"])
            self.email_err.configure(text="Please enter a valid email.")
            ok = False
        else:
            self.email_border.configure(fg_color=C["success"])
            self.email_err.configure(text="")

        if len(pw) < 8:
            self.pw_border.configure(fg_color=C["error"])
            self.pw_err.configure(text="Password must be at least 8 characters.")
            ok = False
        else:
            self.pw_border.configure(fg_color=C["success"])
            self.pw_err.configure(text="")

        if pw != cp:
            self.cp_border.configure(fg_color=C["error"])
            self.cp_err.configure(text="Passwords do not match.")
            ok = False
        else:
            self.cp_border.configure(fg_color=C["success"])
            self.cp_err.configure(text="")

        if not ok:
            return

        try:
            from auth.register import RegisterService
            success, message = RegisterService.register(name, email, pw)
            if success:
                messagebox.showinfo("Success", f"{message}!\nYou can now log in.")
                self.destroy()
            else:
                messagebox.showerror("Registration Failed", message)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# ═══════════════════════════════════════════════════════════════════════
#  Forgot Password Window
# ═══════════════════════════════════════════════════════════════════════
class ForgotPasswordWindow(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Forgot Password | Equinox Financial")
        self.geometry("520x620")
        self.resizable(False, False)
        self.configure(fg_color=C["right_bg"])
        self.grab_set()

        self.update_idletasks()
        x = (self.winfo_screenwidth() - 520) // 2
        y = (self.winfo_screenheight() - 620) // 2
        self.geometry(f"520x620+{x}+{y}")

        card = ctk.CTkFrame(self, fg_color=C["card_bg"], corner_radius=20)
        card.pack(fill="both", expand=True, padx=24, pady=24)

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=40, pady=32)

        # Header
        ctk.CTkLabel(
            inner, text="\U0001F511", font=("Segoe UI", 36),
        ).pack(anchor="center")
        ctk.CTkLabel(
            inner, text="Forgot Password?",
            font=("Segoe UI", 24, "bold"), text_color=C["text_dark"],
        ).pack(anchor="center", pady=(4, 0))
        ctk.CTkLabel(
            inner, text="Enter your registered email.\nWe'll send you a reset link.",
            font=("Segoe UI", 13), text_color=C["text_sec"], justify="center",
        ).pack(anchor="center", pady=(4, 0))
        ctk.CTkFrame(inner, fg_color="transparent", height=16).pack()

        # Email field
        self.email_entry, self.email_border, self.email_err = _build_field(
            inner, "Email Address", "\u2709", "Enter your registered email")

        ctk.CTkFrame(inner, fg_color="transparent", height=8).pack()

        # Send Reset Link button
        self.send_btn = ctk.CTkButton(
            inner, text="SEND RESET LINK",
            font=("Segoe UI", 15, "bold"),
            fg_color=C["primary"], hover_color=C["primary_hover"],
            text_color="white", corner_radius=12, height=48,
            cursor="hand2", command=self._on_send_reset,
        )
        self.send_btn.pack(fill="x", pady=(0, 14))

        # Status label (shows after sending)
        self._status = ctk.CTkLabel(
            inner, text="", font=("Segoe UI", 12),
            text_color=C["success"], wraplength=400, justify="center",
        )
        self._status.pack(pady=(0, 10))

        # Back to login
        back = ctk.CTkLabel(
            inner, text="\u2190  Back to Login",
            font=("Segoe UI", 12, "bold"), text_color=C["primary"], cursor="hand2",
        )
        back.pack()
        back.bind("<Button-1>", lambda e: self.destroy())

    def _on_send_reset(self):
        email = self.email_entry.get().strip()
        if not re.match(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", email):
            self.email_border.configure(fg_color=C["error"])
            self.email_err.configure(text="Please enter a valid email address.")
            return

        self.email_border.configure(fg_color=C["success"])
        self.email_err.configure(text="")

        try:
            from auth.forgot_password import request_password_reset
            result = request_password_reset(email)
            if result["success"]:
                token = result.get("token", "")
                self._status.configure(
                    text=f"\u2705  {result['message']}\n\n"
                         f"Your reset token:\n{token}\n\n"
                         f"Copy this token and use it in the\nReset Password window.",
                    text_color=C["success"],
                )
                self.send_btn.configure(text="LINK SENT \u2713", state="disabled")
                # Show "I have the token" button
                ctk.CTkFrame(self, fg_color="transparent", height=4).pack()
                ctk.CTkButton(
                    self, text="I HAVE THE TOKEN \u2014 RESET PASSWORD",
                    font=("Segoe UI", 13, "bold"),
                    fg_color=C["primary"], hover_color=C["primary_hover"],
                    text_color="white", corner_radius=12, height=44,
                    cursor="hand2",
                    command=lambda: self._open_reset(token, email),
                ).pack(fill="x", padx=48, pady=(4, 0))
            else:
                self._status.configure(text=result["message"], text_color=C["error"])
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _open_reset(self, token, email):
        ResetPasswordWindow(self, token, email)


# ═══════════════════════════════════════════════════════════════════════
#  Reset Password Window
# ═══════════════════════════════════════════════════════════════════════
class ResetPasswordWindow(ctk.CTkToplevel):

    def __init__(self, parent, prefilled_token="", prefilled_email=""):
        super().__init__(parent)
        self.title("Reset Password | Equinox Financial")
        self.geometry("520x600")
        self.resizable(False, False)
        self.configure(fg_color=C["right_bg"])
        self.grab_set()

        self.update_idletasks()
        x = (self.winfo_screenwidth() - 520) // 2
        y = (self.winfo_screenheight() - 600) // 2
        self.geometry(f"520x600+{x}+{y}")

        card = ctk.CTkFrame(self, fg_color=C["card_bg"], corner_radius=20)
        card.pack(fill="both", expand=True, padx=24, pady=24)

        inner = ctk.CTkFrame(card, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=40, pady=32)

        # Header
        ctk.CTkLabel(
            inner, text="Set New Password",
            font=("Segoe UI", 24, "bold"), text_color=C["text_dark"],
        ).pack(anchor="w")
        ctk.CTkLabel(
            inner, text="Enter your reset token and new password.",
            font=("Segoe UI", 13), text_color=C["text_sec"],
        ).pack(anchor="w", pady=(2, 0))
        ctk.CTkFrame(inner, fg_color="transparent", height=16).pack()

        # Token field
        self.token_entry, self.token_border, self.token_err = _build_field(
            inner, "Reset Token", "\U0001F511", "Paste your reset token")
        if prefilled_token:
            self.token_entry.insert(0, prefilled_token)
            self.token_border.configure(fg_color=C["success"])

        # New password
        self.pw_entry, self.pw_border, self.pw_err = _build_field(
            inner, "New Password", "\U0001F512", "Enter new password (min 8 chars)", show="\u2022")

        # Confirm new password
        self.cp_entry, self.cp_border, self.cp_err = _build_field(
            inner, "Confirm New Password", "\U0001F512", "Confirm new password", show="\u2022")

        ctk.CTkFrame(inner, fg_color="transparent", height=8).pack()

        # Reset button
        ctk.CTkButton(
            inner, text="RESET PASSWORD",
            font=("Segoe UI", 15, "bold"),
            fg_color=C["primary"], hover_color=C["primary_hover"],
            text_color="white", corner_radius=12, height=48,
            cursor="hand2", command=self._on_reset,
        ).pack(fill="x", pady=(0, 14))

        # Back
        back = ctk.CTkLabel(
            inner, text="\u2190  Back to Login",
            font=("Segoe UI", 12, "bold"), text_color=C["primary"], cursor="hand2",
        )
        back.pack()
        back.bind("<Button-1>", lambda e: self._close_all())

    def _close_all(self):
        """Close this window and the parent ForgotPassword window."""
        parent = self.master
        self.destroy()
        if isinstance(parent, ctk.CTkToplevel):
            parent.destroy()

    def _on_reset(self):
        token = self.token_entry.get().strip()
        pw = self.pw_entry.get()
        cp = self.cp_entry.get()

        ok = True
        if not token:
            self.token_border.configure(fg_color=C["error"])
            self.token_err.configure(text="Please paste your reset token.")
            ok = False
        else:
            self.token_border.configure(fg_color=C["success"])
            self.token_err.configure(text="")

        if len(pw) < 8:
            self.pw_border.configure(fg_color=C["error"])
            self.pw_err.configure(text="Password must be at least 8 characters.")
            ok = False
        else:
            self.pw_border.configure(fg_color=C["success"])
            self.pw_err.configure(text="")

        if pw != cp:
            self.cp_border.configure(fg_color=C["error"])
            self.cp_err.configure(text="Passwords do not match.")
            ok = False
        else:
            self.cp_border.configure(fg_color=C["success"])
            self.cp_err.configure(text="")

        if not ok:
            return

        try:
            from auth.reset_password import reset_password
            result = reset_password(token, pw)
            if result["success"]:
                messagebox.showinfo("Success", f"{result['message']}\n\nYou can now log in with your new password.")
                self._close_all()
            else:
                messagebox.showerror("Reset Failed", result["message"])
        except Exception as e:
            messagebox.showerror("Error", str(e))


# ═══════════════════════════════════════════════════════════════════════
#  Entry point
# ═══════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    # Start the Flask reset-password server in a background thread
    # This handles email reset links at http://localhost:5000/reset-password
    from reset_server import run_reset_server
    flask_thread = threading.Thread(target=run_reset_server, daemon=True)
    flask_thread.start()
    print("Reset server started on http://localhost:5000")

    app = LoginApp()
    app.mainloop()
