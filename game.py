import tkinter as tk
from tkinter import messagebox


# ==============================================================================
# 1. DATA MODELS & CORE DSA IMPLEMENTATIONS (ARRAY-BASED QUEUE & STACK)
# ==============================================================================

class Person:
    """Represents a person waiting to cross the bridge."""
    def __init__(self, pid, name, weight):
        self.pid = pid.strip().upper()
        self.name = name.strip()
        self.weight = weight.strip().capitalize()  # "Normal" or "Heavy"
        self.bonus_claimed = False

    def damage(self):
        return 50 if self.weight == "Heavy" else 5

    def __str__(self):
        return f"{self.pid} ({self.name}, {self.weight} -{self.damage()}%)"


class CircularQueue:
    """Fixed-size Array-based FIFO Queue for people waiting on the left bank."""
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.arr = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def enqueue(self, person):
        if self.is_full():
            return False
        self.rear = (self.rear + 1) % self.capacity
        self.arr[self.rear] = person
        self.size += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        person = self.arr[self.front]
        self.arr[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        if self.size == 0:
            self.front = 0
            self.rear = -1
        return person

    def peek(self):
        return None if self.is_empty() else self.arr[self.front]

    def to_list(self):
        return [self.arr[(self.front + i) % self.capacity] for i in range(self.size)]

    def find_by_id(self, pid):
        target = pid.strip().upper()
        for i in range(self.size):
            idx = (self.front + i) % self.capacity
            if self.arr[idx].pid == target:
                return self.arr[idx]
        return None

    def update_by_id(self, pid, new_name=None, new_weight=None):
        person = self.find_by_id(pid)
        if person:
            if new_name:
                person.name = new_name.strip()
            if new_weight in ("Normal", "Heavy"):
                person.weight = new_weight
            return person
        return None

    def delete_by_id(self, pid):
        if self.is_empty():
            return None
        target = pid.strip().upper()
        items = self.to_list()
        removed = None
        remaining = []
        for p in items:
            if p.pid == target and removed is None:
                removed = p
            else:
                remaining.append(p)
        if removed is None:
            return None
        # Rebuild circular array preserving FIFO order
        self.arr = [None] * self.capacity
        self.front = 0
        self.rear = -1
        self.size = 0
        for p in remaining:
            self.enqueue(p)
        return removed


class ArrayStack:
    """Fixed-size Array-based LIFO Stack for temporarily holding heavy people."""
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.arr = [None] * capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def size(self):
        return self.top + 1

    def push(self, person):
        if self.is_full():
            return False
        self.top += 1
        self.arr[self.top] = person
        return True

    def pop(self):
        if self.is_empty():
            return None
        person = self.arr[self.top]
        self.arr[self.top] = None
        self.top -= 1
        return person

    def peek(self):
        return None if self.is_empty() else self.arr[self.top]

    def to_list(self):
        # Top to Bottom
        return [self.arr[i] for i in range(self.top, -1, -1)]

    def find_by_id(self, pid):
        target = pid.strip().upper()
        for i in range(self.top, -1, -1):
            if self.arr[i].pid == target:
                return self.arr[i]
        return None

    def update_by_id(self, pid, new_name=None, new_weight=None):
        person = self.find_by_id(pid)
        if person:
            if new_name:
                person.name = new_name.strip()
            if new_weight in ("Normal", "Heavy"):
                person.weight = new_weight
            return person
        return None

    def delete_by_id(self, pid):
        if self.is_empty():
            return None
        target = pid.strip().upper()
        removed = None
        remaining = []
        for i in range(self.top + 1):
            if self.arr[i].pid == target and removed is None:
                removed = self.arr[i]
            else:
                remaining.append(self.arr[i])
        if removed is None:
            return None
        self.arr = [None] * self.capacity
        self.top = -1
        for p in remaining:
            self.push(p)
        return removed


# ==============================================================================
# 2. CUSTOM MODERN BUTTON (CROSS-PLATFORM CONSISTENT COLORS)
# ==============================================================================

class ModernButton(tk.Label):
    """Flat, hover-reactive button that looks clean on Windows, macOS, and Linux."""
    def __init__(self, master, text, command, bg="#3B82F6", hover_bg="#2563EB",
                 fg="#FFFFFF", font=("Segoe UI", 9, "bold"), padx=10, pady=5, width=None):
        opts = dict(
            text=text,
            bg=bg,
            fg=fg,
            font=font,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )
        if width is not None:
            opts["width"] = width
        super().__init__(master, **opts)
        self._bg = bg
        self._hover_bg = hover_bg
        self._command = command
        self._enabled = True

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _on_enter(self, _event):
        if self._enabled:
            self.configure(bg=self._hover_bg)

    def _on_leave(self, _event):
        if self._enabled:
            self.configure(bg=self._bg)

    def _on_click(self, _event):
        if self._enabled and self._command:
            self._command()

    def set_enabled(self, enabled):
        self._enabled = enabled
        if enabled:
            self.configure(bg=self._bg, cursor="hand2")
        else:
            self.configure(bg="#334155", cursor="arrow")


# ==============================================================================
# 3. MAIN GUI APPLICATION
# ==============================================================================

class CrossMeApp:
    # Color Palette (Modern Dark Slate)
    BG = "#0F172A"
    CARD = "#1E293B"
    BORDER = "#334155"
    TEXT = "#F8FAFC"
    MUTED = "#94A3B8"
    NORMAL_COLOR = "#38BDF8"
    HEAVY_COLOR = "#F97316"
    GREEN = "#22C55E"
    RED = "#EF4444"
    AMBER = "#F59E0B"
    PURPLE = "#A855F7"
    HIGHLIGHT = "#FACC15"

    def __init__(self, root):
        self.root = root
        self.root.title("CROSS ME — Bridge Crossing DSA Challenge (Queue + Stack + CRUD)")
        self.root.geometry("1120x680")
        self.root.minsize(1000, 620)
        self.root.configure(bg=self.BG)

        # Keyboard shortcut: Ctrl+R to reset anytime
        self.root.bind("<Control-r>", lambda _e: self.reset_default_game())
        self.root.bind("<Control-R>", lambda _e: self.reset_default_game())

        # Game state
        self.capacity = 12
        self.queue = CircularQueue(self.capacity)
        self.stack = ArrayStack(self.capacity)
        self.crossed = []
        self.bridge_health = 100
        self.score = 0
        self.bonus = 0
        self.game_over = False
        self.victory = False
        self.is_animating = False
        self.anim_person = None
        self.anim_progress = 0.0
        self.highlight_pid = None

        self._build_ui()
        self.reset_default_game(initial=True)

    # ------------------------------------------------------------------
    # UI CONSTRUCTION
    # ------------------------------------------------------------------
    def _build_ui(self):
        # 1. TOP HEADER BAR
        header = tk.Frame(self.root, bg=self.CARD, highlightbackground=self.BORDER, highlightthickness=1)
        header.pack(fill="x", padx=14, pady=(10, 6))

        left_hdr = tk.Frame(header, bg=self.CARD)
        left_hdr.pack(side="left", padx=14, pady=8)
        tk.Label(
            left_hdr,
            text="CROSS ME — BRIDGE CROSSING CHALLENGE",
            bg=self.CARD, fg=self.TEXT, font=("Segoe UI", 13, "bold")
        ).pack(anchor="w")
        tk.Label(
            left_hdr,
            text="DSA: Array Circular Queue (FIFO) + Array Stack (LIFO)  |  Normal: -5%  |  Heavy: -50%",
            bg=self.CARD, fg=self.MUTED, font=("Segoe UI", 9)
        ).pack(anchor="w")

        # Scoreboard cards + Top Reset button on the right of header
        right_hdr = tk.Frame(header, bg=self.CARD)
        right_hdr.pack(side="right", padx=14, pady=6)

        self.lbl_health = self._stat_pill(right_hdr, "BRIDGE HEALTH", "100%", self.GREEN)
        self.lbl_score = self._stat_pill(right_hdr, "BASE SCORE", "0", self.NORMAL_COLOR)
        self.lbl_bonus = self._stat_pill(right_hdr, "STACK BONUS", "0", self.PURPLE)
        self.lbl_total = self._stat_pill(right_hdr, "TOTAL SCORE", "0", self.HIGHLIGHT)

        self.btn_top_reset = ModernButton(
            right_hdr, "RESET\n(Ctrl+R)", self.reset_default_game,
            bg="#E11D48", hover_bg="#BE123C", font=("Segoe UI", 8, "bold"), padx=12, pady=6
        )
        self.btn_top_reset.pack(side="left", padx=(8, 0))

        # 2. VISUAL STAGE (STACK BAY + BRIDGE & QUEUE CANVAS)
        stage_container = tk.Frame(self.root, bg=self.BG)
        stage_container.pack(fill="both", expand=True, padx=14, pady=4)

        # Left visual card: LIFO Stack Bay
        stack_frame = tk.Frame(
            stage_container, bg=self.CARD, width=210,
            highlightbackground=self.BORDER, highlightthickness=1
        )
        stack_frame.pack(side="left", fill="y", padx=(0, 10))
        stack_frame.pack_propagate(False)

        stack_hdr = tk.Frame(stack_frame, bg=self.CARD)
        stack_hdr.pack(fill="x", padx=10, pady=(8, 4))
        tk.Label(
            stack_hdr, text="HOLDING STACK (LIFO)",
            bg=self.CARD, fg=self.PURPLE, font=("Segoe UI", 10, "bold")
        ).pack(anchor="w")
        self.lbl_stack_meta = tk.Label(
            stack_hdr, text="top = -1  |  size = 0/12",
            bg=self.CARD, fg=self.MUTED, font=("Consolas", 8)
        )
        self.lbl_stack_meta.pack(anchor="w")

        self.stack_canvas = tk.Canvas(
            stack_frame, bg="#0B1220", highlightthickness=0
        )
        self.stack_canvas.pack(fill="both", expand=True, padx=8, pady=(2, 8))
        self.stack_canvas.bind("<Configure>", lambda _e: self._draw_stack())

        # Right visual card: Bridge, Waiting Queue & Right Bank
        bridge_frame = tk.Frame(
            stage_container, bg=self.CARD,
            highlightbackground=self.BORDER, highlightthickness=1
        )
        bridge_frame.pack(side="left", fill="both", expand=True)

        bridge_hdr = tk.Frame(bridge_frame, bg=self.CARD)
        bridge_hdr.pack(fill="x", padx=12, pady=(8, 4))
        tk.Label(
            bridge_hdr, text="LIVE BRIDGE & QUEUE SIMULATION (FIFO)",
            bg=self.CARD, fg=self.NORMAL_COLOR, font=("Segoe UI", 10, "bold")
        ).pack(side="left")
        self.lbl_queue_meta = tk.Label(
            bridge_hdr, text="front = 0  |  rear = -1  |  size = 0/12",
            bg=self.CARD, fg=self.MUTED, font=("Consolas", 9)
        )
        self.lbl_queue_meta.pack(side="right")

        self.stage_canvas = tk.Canvas(
            bridge_frame, bg="#0B1220", highlightthickness=0, height=250
        )
        self.stage_canvas.pack(fill="both", expand=True, padx=8, pady=(2, 8))
        self.stage_canvas.bind("<Configure>", lambda _e: self._draw_stage())

        # 3. BOTTOM PANEL: GAME ACTIONS | CRUD PANEL | ACTIVITY LOG
        bottom = tk.Frame(self.root, bg=self.BG, height=230)
        bottom.pack(fill="x", padx=14, pady=(6, 10))
        bottom.pack_propagate(False)

        # --- Panel A: Game Controls ---
        ctrl_card = tk.Frame(
            bottom, bg=self.CARD, width=270,
            highlightbackground=self.BORDER, highlightthickness=1
        )
        ctrl_card.pack(side="left", fill="y", padx=(0, 10))
        ctrl_card.pack_propagate(False)

        tk.Label(
            ctrl_card, text="GAME ACTIONS (DSA OPS)",
            bg=self.CARD, fg=self.TEXT, font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=12, pady=(8, 4))

        btn_box = tk.Frame(ctrl_card, bg=self.CARD)
        btn_box.pack(fill="both", expand=True, padx=12, pady=(0, 8))

        self.btn_cross = ModernButton(
            btn_box, "1. Cross Bridge  (Dequeue)", self.cross_bridge,
            bg="#16A34A", hover_bg="#15803D"
        )
        self.btn_cross.pack(fill="x", pady=2)

        self.btn_push = ModernButton(
            btn_box, "2. Push Front -> Stack", self.push_to_stack,
            bg="#9333EA", hover_bg="#7E22CE"
        )
        self.btn_push.pack(fill="x", pady=2)

        self.btn_pop = ModernButton(
            btn_box, "3. Pop Stack -> Queue Rear", self.pop_from_stack,
            bg="#2563EB", hover_bg="#1D4ED8"
        )
        self.btn_pop.pack(fill="x", pady=2)

        self.btn_rotate = ModernButton(
            btn_box, "4. Move Front -> Queue Rear", self.move_to_rear,
            bg="#D97706", hover_bg="#B45309"
        )
        self.btn_rotate.pack(fill="x", pady=2)

        self.btn_reset = ModernButton(
            btn_box, "Reset Default 7-Person Game", self.reset_default_game,
            bg="#E11D48", hover_bg="#BE123C"
        )
        self.btn_reset.pack(fill="x", pady=(4, 0))

        # --- Panel B: CRUD Panel ---
        crud_card = tk.Frame(
            bottom, bg=self.CARD, width=330,
            highlightbackground=self.BORDER, highlightthickness=1
        )
        crud_card.pack(side="left", fill="y", padx=(0, 10))
        crud_card.pack_propagate(False)

        tk.Label(
            crud_card, text="CRUD OPERATIONS (QUEUE & STACK)",
            bg=self.CARD, fg=self.TEXT, font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=12, pady=(8, 4))

        form = tk.Frame(crud_card, bg=self.CARD)
        form.pack(fill="x", padx=12)

        # Row 1: ID + Name
        row1 = tk.Frame(form, bg=self.CARD)
        row1.pack(fill="x", pady=2)

        id_col = tk.Frame(row1, bg=self.CARD)
        id_col.pack(side="left", fill="x", expand=True, padx=(0, 6))
        tk.Label(id_col, text="Person ID (e.g., P8)", bg=self.CARD, fg=self.MUTED, font=("Segoe UI", 8)).pack(anchor="w")
        self.entry_id = tk.Entry(
            id_col, bg="#0F172A", fg=self.TEXT, insertbackground=self.TEXT,
            relief="flat", highlightbackground=self.BORDER, highlightthickness=1,
            font=("Segoe UI", 9)
        )
        self.entry_id.pack(fill="x", ipady=3)

        name_col = tk.Frame(row1, bg=self.CARD)
        name_col.pack(side="left", fill="x", expand=True)
        tk.Label(name_col, text="Name", bg=self.CARD, fg=self.MUTED, font=("Segoe UI", 8)).pack(anchor="w")
        self.entry_name = tk.Entry(
            name_col, bg="#0F172A", fg=self.TEXT, insertbackground=self.TEXT,
            relief="flat", highlightbackground=self.BORDER, highlightthickness=1,
            font=("Segoe UI", 9)
        )
        self.entry_name.pack(fill="x", ipady=3)

        # Row 2: Weight Toggle
        row2 = tk.Frame(form, bg=self.CARD)
        row2.pack(fill="x", pady=(4, 4))
        tk.Label(row2, text="Weight Category:", bg=self.CARD, fg=self.MUTED, font=("Segoe UI", 8)).pack(side="left", padx=(0, 8))

        self.weight_var = tk.StringVar(value="Normal")
        rb_normal = tk.Radiobutton(
            row2, text="Normal (-5%)", variable=self.weight_var, value="Normal",
            bg=self.CARD, fg=self.NORMAL_COLOR, selectcolor="#0F172A",
            activebackground=self.CARD, activeforeground=self.NORMAL_COLOR,
            font=("Segoe UI", 9, "bold"), cursor="hand2"
        )
        rb_normal.pack(side="left", padx=(0, 10))

        rb_heavy = tk.Radiobutton(
            row2, text="Heavy (-50%)", variable=self.weight_var, value="Heavy",
            bg=self.CARD, fg=self.HEAVY_COLOR, selectcolor="#0F172A",
            activebackground=self.CARD, activeforeground=self.HEAVY_COLOR,
            font=("Segoe UI", 9, "bold"), cursor="hand2"
        )
        rb_heavy.pack(side="left")

        # CRUD Action Buttons (2x2 Grid)
        crud_btns = tk.Frame(crud_card, bg=self.CARD)
        crud_btns.pack(fill="both", expand=True, padx=12, pady=(2, 8))
        crud_btns.columnconfigure(0, weight=1)
        crud_btns.columnconfigure(1, weight=1)

        ModernButton(
            crud_btns, "+ Create (Enqueue)", self.crud_create,
            bg="#0EA5E9", hover_bg="#0284C7"
        ).grid(row=0, column=0, sticky="ew", padx=(0, 4), pady=3)

        ModernButton(
            crud_btns, "Read (Search ID)", self.crud_read,
            bg="#6366F1", hover_bg="#4F46E5"
        ).grid(row=0, column=1, sticky="ew", padx=(4, 0), pady=3)

        ModernButton(
            crud_btns, "Update Person", self.crud_update,
            bg="#F59E0B", hover_bg="#D97706"
        ).grid(row=1, column=0, sticky="ew", padx=(0, 4), pady=3)

        ModernButton(
            crud_btns, "Delete Person", self.crud_delete,
            bg="#EF4444", hover_bg="#DC2626"
        ).grid(row=1, column=1, sticky="ew", padx=(4, 0), pady=3)

        # --- Panel C: Operation Log ---
        log_card = tk.Frame(
            bottom, bg=self.CARD,
            highlightbackground=self.BORDER, highlightthickness=1
        )
        log_card.pack(side="left", fill="both", expand=True)

        log_hdr = tk.Frame(log_card, bg=self.CARD)
        log_hdr.pack(fill="x", padx=12, pady=(8, 4))
        tk.Label(
            log_hdr, text="OPERATION OUTPUT LOG",
            bg=self.CARD, fg=self.TEXT, font=("Segoe UI", 10, "bold")
        ).pack(side="left")
        ModernButton(
            log_hdr, "Clear Log", self._clear_log,
            bg="#334155", hover_bg="#475569", font=("Segoe UI", 8, "bold"), padx=8, pady=2
        ).pack(side="right")

        log_wrap = tk.Frame(log_card, bg="#0B1220")
        log_wrap.pack(fill="both", expand=True, padx=10, pady=(2, 8))

        scrollbar = tk.Scrollbar(log_wrap)
        scrollbar.pack(side="right", fill="y")

        self.log_text = tk.Text(
            log_wrap, bg="#0B1220", fg="#E2E8F0", font=("Consolas", 9),
            relief="flat", height=9, wrap="word", state="disabled",
            yscrollcommand=scrollbar.set, padx=8, pady=6
        )
        self.log_text.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.log_text.yview)

        # Colored log tags
        self.log_text.tag_config("info", foreground="#38BDF8")
        self.log_text.tag_config("ok", foreground="#4ADE80")
        self.log_text.tag_config("warn", foreground="#FBBF24")
        self.log_text.tag_config("err", foreground="#F87171")
        self.log_text.tag_config("bonus", foreground="#C084FC")

    def _stat_pill(self, parent, title, value, color):
        box = tk.Frame(parent, bg="#0F172A", highlightbackground=self.BORDER, highlightthickness=1)
        box.pack(side="left", padx=4)
        tk.Label(box, text=title, bg="#0F172A", fg=self.MUTED, font=("Segoe UI", 7, "bold")).pack(padx=10, pady=(4, 0))
        lbl = tk.Label(box, text=value, bg="#0F172A", fg=color, font=("Segoe UI", 12, "bold"))
        lbl.pack(padx=10, pady=(0, 4))
        return lbl

    # ------------------------------------------------------------------
    # LOGGING & UI REFRESH
    # ------------------------------------------------------------------
    def log(self, message, tag="info"):
        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"> {message}\n", tag)
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _clear_log(self):
        self.log_text.configure(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.configure(state="disabled")

    def _set_controls_enabled(self, enabled):
        for btn in (self.btn_cross, self.btn_push, self.btn_pop, self.btn_rotate):
            btn.set_enabled(enabled)

    def refresh_all(self):
        # Update scoreboard
        health_color = self.GREEN if self.bridge_health > 50 else (self.AMBER if self.bridge_health > 20 else self.RED)
        self.lbl_health.configure(text=f"{self.bridge_health}%", fg=health_color)
        self.lbl_score.configure(text=str(self.score))
        self.lbl_bonus.configure(text=str(self.bonus))
        self.lbl_total.configure(text=str(self.score + self.bonus))

        # Update pointer metadata
        self.lbl_queue_meta.configure(
            text=f"front = {self.queue.front}  |  rear = {self.queue.rear}  |  size = {self.queue.size}/{self.capacity}"
        )
        self.lbl_stack_meta.configure(
            text=f"top = {self.stack.top}  |  size = {self.stack.size()}/{self.capacity}"
        )

        self._draw_stack()
        self._draw_stage()

    # ------------------------------------------------------------------
    # CANVAS DRAWING (STACK + BRIDGE + QUEUE + RIGHT BANK)
    # ------------------------------------------------------------------
    def _draw_stack(self):
        c = self.stack_canvas
        c.delete("all")
        w = max(c.winfo_width(), 190)
        h = max(c.winfo_height(), 240)

        pad_x = 18
        top_y = 26
        bot_y = h - 18
        c.create_line(pad_x, top_y, pad_x, bot_y, width=3, fill="#475569")
        c.create_line(w - pad_x, top_y, w - pad_x, bot_y, width=3, fill="#475569")
        c.create_line(pad_x, bot_y, w - pad_x, bot_y, width=3, fill="#475569")
        c.create_text(w // 2, 12, text="OPEN TOP (PUSH / POP)", fill=self.MUTED, font=("Segoe UI", 8, "bold"))

        items_bottom_up = list(reversed(self.stack.to_list()))
        if not items_bottom_up:
            c.create_text(
                w // 2, (top_y + bot_y) // 2,
                text="STACK EMPTY\n\nPush heavy people\nhere to let normal\npeople cross first!",
                fill="#475569", font=("Segoe UI", 9), justify="center"
            )
            return

        slot_h = 34
        gap = 5
        for idx, person in enumerate(items_bottom_up):
            y2 = bot_y - 6 - idx * (slot_h + gap)
            y1 = y2 - slot_h
            if y1 < top_y:
                break

            fill_col = self.HEAVY_COLOR if person.weight == "Heavy" else self.NORMAL_COLOR
            outline_col = self.HIGHLIGHT if person.pid == self.highlight_pid else "#0F172A"
            outline_w = 3 if person.pid == self.highlight_pid else 1

            c.create_rectangle(
                pad_x + 6, y1, w - pad_x - 6, y2,
                fill=fill_col, outline=outline_col, width=outline_w
            )
            label = f"{person.pid} | {person.name[:8]} (-{person.damage()}%)"
            c.create_text(
                w // 2, (y1 + y2) // 2, text=label,
                fill="#0F172A", font=("Segoe UI", 8, "bold")
            )

            if idx == len(items_bottom_up) - 1:
                c.create_text(
                    w // 2, y1 - 9, text="▼ TOP",
                    fill=self.HIGHLIGHT, font=("Segoe UI", 8, "bold")
                )

    def _draw_person_avatar(self, canvas, cx, base_y, person, is_front=False):
        """Draws a clean geometric person sprite on the bridge/bank canvas."""
        is_heavy = person.weight == "Heavy"
        body_col = self.HEAVY_COLOR if is_heavy else self.NORMAL_COLOR
        body_w = 15 if is_heavy else 11
        body_h = 26 if is_heavy else 24
        head_r = 8 if is_heavy else 7

        if person.pid == self.highlight_pid:
            canvas.create_oval(
                cx - body_w - 7, base_y - body_h - head_r * 2 - 10,
                cx + body_w + 7, base_y + 4,
                outline=self.HIGHLIGHT, width=2, dash=(4, 2)
            )

        canvas.create_rectangle(
            cx - body_w, base_y - body_h, cx + body_w, base_y,
            fill=body_col, outline="#0F172A", width=1
        )
        canvas.create_oval(
            cx - head_r, base_y - body_h - head_r * 2 - 1,
            cx + head_r, base_y - body_h - 1,
            fill="#FDE68A", outline="#0F172A", width=1
        )
        canvas.create_text(
            cx, base_y - body_h // 2, text=person.pid,
            fill="#0F172A", font=("Segoe UI", 8, "bold")
        )
        canvas.create_text(
            cx, base_y + 11, text=person.name[:7],
            fill=self.TEXT, font=("Segoe UI", 8)
        )
        dmg_col = "#FCA5A5" if is_heavy else "#93C5FD"
        canvas.create_text(
            cx, base_y + 23, text=f"-{person.damage()}%",
            fill=dmg_col, font=("Consolas", 8, "bold")
        )

        if is_front:
            canvas.create_text(
                cx, base_y - body_h - head_r * 2 - 13, text="FRONT ▼",
                fill=self.HIGHLIGHT, font=("Segoe UI", 8, "bold")
            )

    def _draw_stage(self):
        c = self.stage_canvas
        c.delete("all")
        w = max(c.winfo_width(), 820)
        h = max(c.winfo_height(), 250)

        ground_y = int(h * 0.62)
        left_edge = int(w * 0.42)
        right_edge = int(w * 0.65)

        c.create_rectangle(0, 0, w, ground_y, fill="#0B1220", outline="")
        c.create_rectangle(left_edge, ground_y + 14, right_edge, h, fill="#0C4A6E", outline="")
        for ry in range(ground_y + 28, h - 10, 18):
            c.create_line(left_edge + 12, ry, right_edge - 12, ry, fill="#0284C7", dash=(10, 8), width=2)

        c.create_rectangle(0, ground_y, left_edge, h, fill="#1E293B", outline="")
        c.create_rectangle(0, ground_y, left_edge, ground_y + 8, fill="#15803D", outline="")
        c.create_text(14, 16, text="LEFT BANK — WAITING QUEUE (FIFO)", anchor="w",
                      fill=self.NORMAL_COLOR, font=("Segoe UI", 9, "bold"))

        c.create_rectangle(right_edge, ground_y, w, h, fill="#1E293B", outline="")
        c.create_rectangle(right_edge, ground_y, w, ground_y + 8, fill="#15803D", outline="")
        c.create_text(right_edge + 12, 16, text=f"RIGHT BANK — CROSSED ({len(self.crossed)})", anchor="w",
                      fill=self.GREEN, font=("Segoe UI", 9, "bold"))

        bar_w = right_edge - left_edge - 16
        bar_x1 = left_edge + 8
        bar_y1 = 22
        bar_h = 16
        c.create_text(
            (left_edge + right_edge) // 2, 12,
            text=f"BRIDGE HEALTH: {self.bridge_health}%",
            fill=self.TEXT, font=("Segoe UI", 8, "bold")
        )
        c.create_rectangle(bar_x1, bar_y1, bar_x1 + bar_w, bar_y1 + bar_h,
                           fill="#1E293B", outline="#475569", width=1)
        fill_w = int(bar_w * (max(0, self.bridge_health) / 100.0))
        bar_col = self.GREEN if self.bridge_health > 50 else (self.AMBER if self.bridge_health > 20 else self.RED)
        if fill_w > 2:
            c.create_rectangle(bar_x1 + 1, bar_y1 + 1, bar_x1 + fill_w - 1, bar_y1 + bar_h - 1,
                               fill=bar_col, outline="")

        if self.bridge_health > 0:
            bridge_col = "#92400E" if self.bridge_health > 50 else ("#B45309" if self.bridge_health > 20 else "#991B1B")
            mid_x = (left_edge + right_edge) // 2
            c.create_line(left_edge, ground_y - 34, left_edge, ground_y, fill="#64748B", width=4)
            c.create_line(right_edge, ground_y - 34, right_edge, ground_y, fill="#64748B", width=4)
            c.create_line(left_edge, ground_y - 30, mid_x, ground_y - 4, fill="#94A3B8", width=2)
            c.create_line(right_edge, ground_y - 30, mid_x, ground_y - 4, fill="#94A3B8", width=2)
            c.create_rectangle(left_edge, ground_y, right_edge, ground_y + 12,
                               fill=bridge_col, outline="#451A03", width=1)
            for px in range(left_edge + 14, right_edge, 16):
                c.create_line(px, ground_y, px, ground_y + 12, fill="#451A03", width=1)
        else:
            mid_x = (left_edge + right_edge) // 2
            c.create_line(left_edge, ground_y + 4, mid_x - 14, ground_y + 42, fill="#991B1B", width=9)
            c.create_line(right_edge, ground_y + 4, mid_x + 14, ground_y + 42, fill="#991B1B", width=9)
            c.create_text(mid_x, ground_y - 25, text="BRIDGE COLLAPSED!",
                          fill=self.RED, font=("Segoe UI", 12, "bold"))

        q_items = self.queue.to_list()
        max_visible = 7
        spacing = max(44, (left_edge - 34) // max(1, min(len(q_items), max_visible)))
        for idx, person in enumerate(q_items[:max_visible]):
            cx = left_edge - 26 - idx * spacing
            if cx < 24:
                break
            self._draw_person_avatar(c, cx, ground_y, person, is_front=(idx == 0))

        if len(q_items) > max_visible:
            c.create_text(
                14, ground_y + 42, anchor="w",
                text=f"+ {len(q_items) - max_visible} more waiting at REAR...",
                fill=self.AMBER, font=("Segoe UI", 8, "bold")
            )
        elif not q_items and not self.anim_person:
            c.create_text(
                left_edge // 2, ground_y - 24,
                text="QUEUE EMPTY", fill="#475569", font=("Segoe UI", 10, "bold")
            )

        if self.crossed:
            r_area_w = w - right_edge - 30
            r_spacing = min(46, max(32, r_area_w // max(1, len(self.crossed))))
            for idx, person in enumerate(self.crossed):
                cx = right_edge + 24 + idx * r_spacing
                if cx > w - 18:
                    break
                self._draw_person_avatar(c, cx, ground_y, person, is_front=False)
        else:
            c.create_text(
                right_edge + (w - right_edge) // 2, ground_y - 24,
                text="No one crossed yet", fill="#475569", font=("Segoe UI", 9)
            )

        if self.anim_person is not None:
            cur_x = int(left_edge + (right_edge - left_edge) * self.anim_progress)
            bob = -4 if int(self.anim_progress * 16) % 2 == 0 else 0
            self._draw_person_avatar(c, cur_x, ground_y + bob, self.anim_person, is_front=False)

        if self.victory:
            c.create_rectangle(
                left_edge - 60, 56, right_edge + 60, 114,
                fill="#14532D", outline=self.GREEN, width=2
            )
            c.create_text(
                (left_edge + right_edge) // 2, 76,
                text="ALL CROSSED SAFELY! VICTORY!",
                fill="#BBF7D0", font=("Segoe UI", 12, "bold")
            )
            c.create_text(
                (left_edge + right_edge) // 2, 98,
                text=f"Final Health: {self.bridge_health}%  |  Total Score: {self.score + self.bonus}",
                fill=self.TEXT, font=("Segoe UI", 9, "bold")
            )

    # ------------------------------------------------------------------
    # GAME OPERATIONS (QUEUE + STACK)
    # ------------------------------------------------------------------
    def reset_default_game(self, initial=False):
        if self.is_animating:
            return
        self.queue = CircularQueue(self.capacity)
        self.stack = ArrayStack(self.capacity)
        self.crossed = []
        self.bridge_health = 100
        self.score = 0
        self.bonus = 0
        self.game_over = False
        self.victory = False
        self.anim_person = None
        self.highlight_pid = None

        default_people = [
            Person("P1", "Aarav", "Normal"),
            Person("P2", "Diya", "Normal"),
            Person("P3", "Kabir", "Normal"),
            Person("P4", "Meera", "Normal"),
            Person("P5", "Rohan", "Heavy"),
            Person("P6", "Ananya", "Normal"),
            Person("P7", "Vikram", "Normal"),
        ]
        for p in default_people:
            self.queue.enqueue(p)

        self._set_controls_enabled(True)
        self.refresh_all()
        if initial:
            self.log("Loaded default 7-person challenge (P5 is Heavy -50%). Bridge Health: 100%.", "info")
            self.log("TIP: Push Heavy people onto the Stack so Normal people cross first for +50 Bonus!", "bonus")
        else:
            self.log("[RESET] Game reset to default 7-person challenge (Bridge Health: 100%).", "info")

    def cross_bridge(self):
        if self.is_animating:
            return
        if self.game_over or self.victory:
            self.log("[!] Game ended. Click RESET or press Ctrl+R to play again.", "warn")
            return
        if self.queue.is_empty():
            self.log("[!] Queue Underflow: No one is waiting in the Queue to cross.", "err")
            return

        self.highlight_pid = None
        person = self.queue.dequeue()
        self.anim_person = person
        self.anim_progress = 0.0
        self.is_animating = True
        self._set_controls_enabled(False)

        will_collapse = (self.bridge_health - person.damage()) <= 0
        self.log(f"[CROSS] Dequeued {person} -> walking onto the bridge...", "info")
        self._animate_crossing(will_collapse)

    def _animate_crossing(self, will_collapse):
        target = 0.50 if will_collapse else 1.0
        self.anim_progress += 0.06

        if self.anim_progress < target:
            self._draw_stage()
            self.root.after(22, lambda: self._animate_crossing(will_collapse))
            return

        person = self.anim_person
        dmg = person.damage()
        self.bridge_health = max(0, self.bridge_health - dmg)
        self.anim_person = None
        self.is_animating = False

        if self.bridge_health <= 0:
            self.game_over = True
            self.refresh_all()
            self.log(
                f"[GAME OVER] Bridge collapsed under {person.pid} (-{dmg}%)! Final Score: {self.score + self.bonus}",
                "err"
            )
            messagebox.showwarning(
                "Bridge Collapsed!",
                f"The bridge collapsed under {person.pid} ({person.name})!\n\n"
                f"People Crossed: {len(self.crossed)}\n"
                f"Total Score: {self.score + self.bonus}"
            )
            return

        self.crossed.append(person)
        self.score += 10
        self.log(
            f"[OK] {person.pid} reached Right Bank! (+10 pts, Bridge Health: {self.bridge_health}%)",
            "ok"
        )

        if self.queue.is_empty() and self.stack.is_empty():
            self.victory = True
            self.refresh_all()
            self.log(
                f"[VICTORY] Everyone crossed safely! Health: {self.bridge_health}% | "
                f"Base: {self.score} | Bonus: {self.bonus} | Total: {self.score + self.bonus}",
                "ok"
            )
            messagebox.showinfo(
                "Challenge Complete!",
                f"Everyone crossed the bridge safely!\n\n"
                f"Remaining Bridge Health: {self.bridge_health}%\n"
                f"Base Score: {self.score}\n"
                f"Stack Efficiency Bonus: {self.bonus}\n"
                f"Total Score: {self.score + self.bonus}"
            )
            return

        self._set_controls_enabled(True)
        self.refresh_all()

    def push_to_stack(self):
        if self.is_animating:
            return
        if self.game_over or self.victory:
            self.log("[!] Game ended. Click RESET or press Ctrl+R to continue.", "warn")
            return
        if self.queue.is_empty():
            self.log("[!] Queue Underflow: No one at FRONT of Queue to push.", "err")
            return
        if self.stack.is_full():
            self.log("[!] Stack Overflow: Temporary waiting Stack is full.", "err")
            return

        self.highlight_pid = None
        person = self.queue.dequeue()
        self.stack.push(person)
        self.log(f"[PUSH] Dequeued {person} from Queue and Pushed onto Stack (top={self.stack.top}).", "bonus")
        self.refresh_all()

    def pop_from_stack(self):
        if self.is_animating:
            return
        if self.game_over or self.victory:
            self.log("[!] Game ended. Click RESET or press Ctrl+R to continue.", "warn")
            return
        if self.stack.is_empty():
            self.log("[!] Stack Underflow: Temporary Stack is empty.", "err")
            return
        if self.queue.is_full():
            self.log("[!] Queue Overflow: Cannot move back to Queue; Queue is full.", "err")
            return

        self.highlight_pid = None
        person = self.stack.pop()

        normal_remaining = any(p.weight == "Normal" for p in self.queue.to_list())
        if person.weight == "Heavy" and not normal_remaining and not person.bonus_claimed:
            self.bonus += 50
            person.bonus_claimed = True
            self.log(
                f"[BONUS] Smart Stack usage! Heavy person {person.pid} waited for Normal people (+50 pts).",
                "bonus"
            )

        self.queue.enqueue(person)
        self.log(f"[POP] Popped {person} from Stack and Enqueued at REAR of Queue.", "info")
        self.refresh_all()

    def move_to_rear(self):
        if self.is_animating:
            return
        if self.game_over or self.victory:
            self.log("[!] Game ended. Click RESET or press Ctrl+R to continue.", "warn")
            return
        if self.queue.size <= 1:
            self.log("[!] Need at least 2 people in the Queue to rotate FRONT to REAR.", "warn")
            return

        self.highlight_pid = None
        person = self.queue.dequeue()
        self.queue.enqueue(person)
        self.log(f"[REAR] Rotated {person} from FRONT to REAR of Queue.", "warn")
        self.refresh_all()

    # ------------------------------------------------------------------
    # CRUD OPERATIONS
    # ------------------------------------------------------------------
    def _exists_anywhere(self, pid):
        target = pid.strip().upper()
        if self.queue.find_by_id(target) or self.stack.find_by_id(target):
            return True
        return any(p.pid == target for p in self.crossed)

    def crud_create(self):
        if self.is_animating:
            return
        pid = self.entry_id.get().strip().upper()
        name = self.entry_name.get().strip()
        weight = self.weight_var.get()

        if not pid or not name:
            self.log("[!] CREATE failed: Please enter both Person ID and Name.", "warn")
            return
        if self._exists_anywhere(pid):
            self.log(f"[!] CREATE failed: Person ID '{pid}' already exists.", "err")
            return
        if self.queue.is_full():
            self.log("[!] Queue Overflow: Cannot add more people (max capacity reached).", "err")
            return

        new_person = Person(pid, name, weight)
        self.queue.enqueue(new_person)
        self.victory = False
        if not self.game_over:
            self._set_controls_enabled(True)
        self.highlight_pid = pid
        self.entry_id.delete(0, "end")
        self.entry_name.delete(0, "end")
        self.log(f"[CREATE] Enqueued {new_person} at REAR of Queue.", "ok")
        self.refresh_all()

    def crud_read(self):
        pid = self.entry_id.get().strip().upper()
        if not pid:
            self.log("[!] READ failed: Enter a Person ID to search.", "warn")
            return

        found = self.queue.find_by_id(pid)
        location = "WAITING QUEUE"
        if not found:
            found = self.stack.find_by_id(pid)
            location = "HOLDING STACK"
        if not found:
            for c in self.crossed:
                if c.pid == pid:
                    found = c
                    location = "RIGHT BANK (ALREADY CROSSED)"
                    break

        if found:
            self.highlight_pid = found.pid
            self.entry_name.delete(0, "end")
            self.entry_name.insert(0, found.name)
            self.weight_var.set(found.weight)
            self.log(f"[READ] Found {found} in {location} (highlighted in yellow).", "info")
        else:
            self.highlight_pid = None
            self.log(f"[READ] Person ID '{pid}' not found in Queue, Stack, or Right Bank.", "err")
        self.refresh_all()

    def crud_update(self):
        if self.is_animating:
            return
        pid = self.entry_id.get().strip().upper()
        new_name = self.entry_name.get().strip() or None
        new_weight = self.weight_var.get()

        if not pid:
            self.log("[!] UPDATE failed: Enter the Person ID to update.", "warn")
            return

        updated = self.queue.update_by_id(pid, new_name, new_weight)
        location = "QUEUE"
        if not updated:
            updated = self.stack.update_by_id(pid, new_name, new_weight)
            location = "STACK"

        if updated:
            self.highlight_pid = updated.pid
            self.log(f"[UPDATE] Updated record in {location}: {updated}", "warn")
            self.refresh_all()
        else:
            self.log(
                f"[!] UPDATE failed: '{pid}' not found in Queue or Stack (crossed people cannot be edited).",
                "err"
            )

    def crud_delete(self):
        if self.is_animating:
            return
        pid = self.entry_id.get().strip().upper()
        if not pid:
            self.log("[!] DELETE failed: Enter the Person ID to delete.", "warn")
            return

        removed = self.queue.delete_by_id(pid)
        location = "QUEUE"
        if not removed:
            removed = self.stack.delete_by_id(pid)
            location = "STACK"

        if removed:
            self.highlight_pid = None
            self.log(f"[DELETE] Removed {removed} from {location} (order preserved).", "err")
            self.refresh_all()
        else:
            self.log(f"[!] DELETE failed: '{pid}' not found in Queue or Stack.", "err")


# ==============================================================================
# 4. ENTRY POINT
# ==============================================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = CrossMeApp(root)
    root.mainloop()