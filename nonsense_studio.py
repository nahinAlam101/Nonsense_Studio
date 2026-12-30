import json
import math
import random
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

SETTINGS_FILE = Path(__file__).with_name("settings.json")

THEMES = {
    "Lavender dream": {
        "background": "#f5efff", "card": "#fffcff", "ink": "#342744",
        "muted": "#796d87", "accent": "#8055b5", "accent_hover": "#694397",
        "soft": "#eee4fa", "soft_hover": "#e0d0f2", "border": "#e5d9f0",
    },
    "Citrus pop": {
        "background": "#fff8df", "card": "#fffef7", "ink": "#3d351f",
        "muted": "#817349", "accent": "#d87535", "accent_hover": "#b65b25",
        "soft": "#ffedc2", "soft_hover": "#f7df9c", "border": "#f0dfb4",
    },
    "Ocean arcade": {
        "background": "#eaf7fa", "card": "#fbfeff", "ink": "#183744",
        "muted": "#547480", "accent": "#217f92", "accent_hover": "#166779",
        "soft": "#d5edf0", "soft_hover": "#c3e3e7", "border": "#cfe6eb",
    },
    "Mint chip": {
        "background": "#effbf3", "card": "#fbfffc", "ink": "#244334",
        "muted": "#678575", "accent": "#318c6b", "accent_hover": "#247354",
        "soft": "#dcefe3", "soft_hover": "#cbe5d5", "border": "#d5eadd",
    },
    "Midnight snack": {
        "background": "#242335", "card": "#343248", "ink": "#f2ecff",
        "muted": "#c2b8d3", "accent": "#a96ac1", "accent_hover": "#9255aa",
        "soft": "#4a465f", "soft_hover": "#59516f", "border": "#514c65",
    },
    "Retro arcade": {
        "background": "#100d24", "card": "#211b40", "ink": "#fff6bd",
        "muted": "#aaa2c8", "accent": "#ff72a8", "accent_hover": "#df4f86",
        "soft": "#43cfc5", "soft_hover": "#2caea7", "border": "#6b5d9e",
    },
}

EXCUSES = {
    "Being late": [
        "I was on time in a different time zone. Emotionally, I mean.",
        "A pigeon looked like it needed directions. We both got lost.",
        "My socks were having a meeting and it ran over.",
        "I left early, but my chair had other plans.",
        "The bus arrived early, which feels like an unreasonable thing for a bus to do.",
        "I got trapped in a conversation that had no visible exit.",
        "My alarm and I have different definitions of 'five more minutes.'",
        "I took a shortcut and discovered a whole new long-cut.",
        "I was delayed by a very important staring contest with my front door.",
        "My shoes were ready. The rest of me needed a minute.",
    ],
    "Forgetting something": [
        "I put it somewhere so safe that even I can't find it.",
        "My brain filed it under 'important' and then misplaced the folder.",
        "I remembered it perfectly in a dream. Very realistic dream.",
        "The reminder reminded me, but I forgot to remind myself.",
        "I forgot what I forgot, so technically the problem has disappeared.",
        "My brain opened a new tab and lost the old one.",
        "I wrote it down. The note is now also missing.",
        "I remembered it at exactly the wrong time, as tradition requires.",
        "The thought was here a second ago. It left no forwarding address.",
        "I entrusted the memory to a very unreliable pigeon.",
    ],
    "Avoiding chores": [
        "I'm waiting for the laundry to become emotionally ready.",
        "The dishes and I are respecting each other's boundaries.",
        "I cleaned one thing yesterday. I don't want to overdo it.",
        "The vacuum and I are currently not on speaking terms.",
        "The laundry pile is now a load-bearing structure.",
        "I was about to clean, but the couch looked like it needed company.",
        "The dishes are soaking. Have been. For a character-building amount of time.",
        "I reorganized my playlist instead. Basically the same thing.",
        "The broom is on a well-earned break.",
        "I am letting the dust settle before making any decisions.",
    ],
    "Just because": [
        "A tiny committee in my head voted to postpone it.",
        "Mercury is in retrograde, and so is my motivation.",
        "I was busy rehearsing what I'd say if someone asked why I'm busy.",
        "My imaginary assistant forgot to tell my real assistant. I am both.",
        "My brain is installing an update. Please do not turn me off.",
        "The vibes were unclear, so I rescheduled the entire afternoon.",
        "I made a list, and now I need a little lie-down after all that writing.",
        "A cloud looked unusually persuasive.",
        "I got distracted by a thought about soup. It was a good thought.",
        "I am currently running on the free trial of being organized.",
    ],
}

FORTUNES = [
    "A snack is in your future. You are also in its future.",
    "You will soon find something you lost, in the last place you look.",
    "Today is a great day to pretend you understood the instructions.",
    "Someone will appreciate you. It might be you. That counts.",
    "Beware of chairs that look more comfortable than they are.",
    "A small win is approaching, possibly wearing mismatched socks.",
    "You will make an excellent decision after checking whether you are hungry.",
    "An unexpected message will arrive. It may be a package update.",
    "The next door you open will probably lead to another room.",
    "Your future contains a satisfying click, snap, or lid that finally opens.",
    "A mysterious noise will turn out to be something completely ordinary.",
    "You are closer to finishing than your open tabs would suggest.",
    "Someone nearby is also pretending to know what that button does.",
    "Your lucky number is the number of minutes you can nap without guilt.",
    "The stars say: bring a jacket. The stars are very practical today.",
    "A problem you have been avoiding may be solved by finding the right cable.",
    "Your next cup of tea or coffee will be the correct temperature. Eventually.",
    "A tiny adventure awaits between the sofa and the kitchen.",
    "Today, your greatest strength is remembering why you entered the room.",
    "Good news: the weird noise was not a ghost. Probably.",
]

JOKES = [
    "I told my computer I needed a break. It said, “No problem — I’ll go to sleep.”",
    "Why did the scarecrow get promoted? He was outstanding in his field.",
    "I tried to write a joke about paper. It was tearable.",
    "Why don't eggs tell jokes? They might crack each other up.",
    "I used to hate facial hair, but then it grew on me.",
    "Why did the bicycle fall over? It was two-tired.",
    "I asked my dog what's two minus two. He said nothing.",
    "What do you call a bear with no teeth? A gummy bear.",
    "I bought a boat because it was for sail.",
    "Why was the calendar nervous? Its days were numbered.",
    "I tried to catch fog yesterday. Mist.",
    "What do you call a sleeping dinosaur? A dino-snore.",
    "Why did the tomato blush? It saw the salad dressing.",
    "I made a pencil with two erasers. It was pointless.",
    "Why did the coffee file a police report? It got mugged.",
    "What do clouds wear under their shorts? Thunderwear.",
    "I used to be addicted to soap, but I'm clean now.",
    "Why did the cookie go to the doctor? It felt crumby.",
    "What did one wall say to the other? I'll meet you at the corner.",
    "I don't trust stairs. They're always up to something.",
    "Why did the math book look sad? It had too many problems.",
    "What kind of tree fits in your hand? A palm tree.",
    "I told a joke about construction, but I'm still working on it.",
    "Why did the computer go to the doctor? It caught a virus.",
    "What do you call cheese that isn't yours? Nacho cheese.",
]

ROASTS = [
    "You have the confidence of a printer that says “paper jam” with no paper inside.",
    "Your to-do list has a to-do list. They're both avoiding you.",
    "You bring “I opened the fridge and forgot why” energy to every room.",
    "Your Wi-Fi signal has fewer ups and downs than your plans for today.",
    "You have 47 tabs open and somehow all of them are 'I'll read this later.'",
    "Your calendar looks like it was organized by a raccoon with a marker.",
    "You treat the snooze button like it's a trusted financial advisor.",
    "Your water bottle has been full so long it has started paying rent.",
    "You could procrastinate in a room with nothing in it. Respect.",
    "Your plants don't need a watering schedule; they need a group chat.",
    "You have the energy of a laptop at 4% saying, 'One more episode.'",
    "Your password hint is probably just 'good luck.'",
    "You walk into a room and immediately forget your side quest.",
    "Your laundry chair has achieved furniture status.",
    "You make plans like a person who has never met a Tuesday.",
    "Your phone is at 2%, but somehow you are the one running out of power.",
    "You can turn a five-minute task into a limited series.",
    "Your browser history is 90% looking up things you already knew.",
    "You have the posture of someone trying to read a tiny sign from orbit.",
    "Your inbox has developed its own ecosystem.",
]

COMPLIMENTS = [
    "You make ordinary moments a little more fun.",
    "You have excellent potential for making a very good snack choice.",
    "Somewhere, a houseplant would feel safe in your care. Probably.",
    "You bring a nice amount of human to being a human.",
    "Your curiosity is a delightful little superpower.",
    "You are doing better than your dramatic inner narrator suggests.",
    "You have the courage to keep trying, even when the Wi-Fi is weird.",
    "Your presence improves a room by at least one cozy percentage point.",
    "You are somebody's favorite notification.",
    "You deserve a gold star for making it through today's side quests.",
    "You have good taste in taking a moment to enjoy this silly app.",
    "Your laugh is probably excellent, even if it's currently a snort.",
    "You are capable of figuring things out, one snack break at a time.",
    "You make the world slightly less boring just by being in it.",
    "Your future self is quietly cheering for you.",
]

HEADLINE_SUBJECTS = [
    "Local cat", "Sleepy potato", "Confused wizard", "Tiny duck",
    "Retired pirate", "Ambitious houseplant", "Nervous sandwich",
    "Mysterious pigeon", "Polite dinosaur", "Tiny astronaut",
]
HEADLINE_ACTIONS = [
    "declares a nap emergency at", "challenges the mayor of",
    "opens a snack shop in", "discovers a portal beneath",
    "starts a very small parade outside", "wins a staring contest against",
    "demands a tiny hat from", "publishes a cookbook for",
    "launches a weather balloon over", "forms a jazz trio with",
]
HEADLINE_PLACES = [
    "the laundry basket", "downtown", "a suspiciously normal park",
    "the office kitchen",
    "a very confused bus stop", "the moon's gift shop",
    "the world's smallest castle", "a pile of clean towels",
    "the snack aisle", "the neighborhood group chat",
]
MODES = (
    "Excuse", "Dad joke", "Silly fortune", "Gentle roast",
    "Absurd headline", "Tiny compliment", "Surprise me",
)


class NonsenseStudio:
    def __init__(self, root):
        self.root = root
        self.root.title("Nonsense Studio")
        self.root.geometry("960x760")
        self.root.minsize(760, 640)
        self.theme_name = tk.StringVar(value=self._load_theme())
        self.theme = THEMES[self.theme_name.get()]
        self.theme_targets = []
        self.current_result = None
        self.history_items: list[dict[str, str]] = []
        self.last_by_pool: dict[str, str] = {}
        self.result_job = None
        self.draw_job = None
        self.theme_buttons = {}
        self.dice_value = 1

        self._build_interface()
        self._apply_theme()
        self.root.bind("<Return>", self._generate_from_keyboard)
        self.root.bind("<Control-c>", self._copy_from_keyboard)

    def _track(self, widget, role):
        self.theme_targets.append((widget, role))
        return widget

    def _frame(self, parent, role="background", **kwargs):
        return self._track(tk.Frame(parent, **kwargs), role)

    def _label(self, parent, text="", role="ink", **kwargs):
        return self._track(tk.Label(parent, text=text, **kwargs), role)

    def _button(self, parent, text, command, role="primary", **kwargs):
        kwargs.setdefault("relief", "flat")
        kwargs.setdefault("padx", 18)
        kwargs.setdefault("pady", 9)
        kwargs.setdefault("cursor", "hand2")
        return self._track(
            tk.Button(parent, text=text, command=command, **kwargs),
            role,
        )

    @staticmethod
    def _contrast_text(color):
        channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
        luminance = sum(
            weight * (channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4)
            for weight, channel in zip((0.2126, 0.7152, 0.0722), channels)
        )
        return "#171326" if luminance > 0.179 else "#ffffff"

    def _build_interface(self):
        self.root.configure(padx=24, pady=20)

        topbar = self._frame(self.root)
        topbar.pack(fill="x", pady=(0, 14))
        topbar.columnconfigure(0, weight=1)

        self.brand_label = self._label(
            topbar, text="NONSENSE STUDIO", role="accent",
            font=("Courier", 12, "bold"),
        )
        self.brand_label.grid(row=0, column=0, sticky="w")
        self.title_label = self._label(
            topbar, text="A tiny machine for unlikely words", role="ink",
            font=("TkDefaultFont", 20, "bold"),
        )
        self.title_label.grid(row=1, column=0, sticky="w", pady=(4, 0))
        self.dice_canvas = self._track(
            tk.Canvas(
                topbar, width=84, height=84, borderwidth=0,
                highlightthickness=0,
            ),
            "dice",
        )
        self.dice_canvas.grid(row=0, column=1, rowspan=2, sticky="e", padx=(12, 0))

        workspace = self._frame(self.root)
        workspace.pack(fill="both", expand=True)
        workspace.columnconfigure(0, weight=0, minsize=260)
        workspace.columnconfigure(1, weight=1)
        workspace.rowconfigure(0, weight=1)

        control_panel = self._frame(
            workspace, "card", highlightthickness=2,
        )
        control_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 12), pady=0)

        self._label(
            control_panel, text="01 / CHOOSE MODE", role="muted",
            font=("Courier", 9, "bold"),
        ).pack(anchor="w", padx=16, pady=(16, 7))
        self.mode = tk.StringVar(value="Excuse")
        self.mode_picker = self._combobox(
            control_panel, self.mode, MODES, width=24,
        )
        self.mode_picker.pack(fill="x", padx=16)
        self.mode_picker.bind("<<ComboboxSelected>>", self._update_category_state)

        self._label(
            control_panel, text="02 / EXCUSE TYPE", role="muted",
            font=("Courier", 9, "bold"),
        ).pack(anchor="w", padx=16, pady=(14, 7))
        self.category = tk.StringVar(value="Just because")
        self.category_picker = self._combobox(
            control_panel, self.category, list(EXCUSES), width=24,
        )
        self.category_picker.pack(fill="x", padx=16)

        self._label(
            control_panel, text="03 / COLOR CHANNEL", role="muted",
            font=("Courier", 9, "bold"),
        ).pack(anchor="w", padx=16, pady=(16, 7))
        theme_row = self._frame(control_panel)
        theme_row.pack(fill="x", padx=16)
        for column, (name, palette) in enumerate(THEMES.items()):
            button = tk.Button(
                theme_row, text=name, command=lambda choice=name: self._select_theme(choice),
                bg=palette["accent"], fg="white", activebackground=palette["accent_hover"],
                activeforeground="white", relief="flat", padx=5, pady=8,
                cursor="hand2", font=("TkDefaultFont", 9, "bold"),
            )
            button.grid(
                row=column // 2, column=column % 2, sticky="ew",
                padx=(0 if column % 2 == 0 else 4, 4 if column % 2 == 0 else 0),
                pady=(0, 4),
            )
            theme_row.columnconfigure(0, weight=1)
            theme_row.columnconfigure(1, weight=1)
            self.theme_buttons[name] = button

        self.generate_button = self._button(
            control_panel, "▶  GENERATE", self.generate, padx=12, pady=12,
            font=("Courier", 11, "bold"),
        )
        self.generate_button.pack(fill="x", padx=16, pady=(16, 7))
        self._button(
            control_panel, "COPY RESULT", self.copy_result, role="soft",
            font=("TkDefaultFont", 10, "bold"), padx=8, pady=9,
        ).pack(fill="x", padx=16)

        right_column = self._frame(workspace)
        right_column.grid(row=0, column=1, sticky="nsew")

        self.result_card = self._frame(
            right_column, "result", highlightthickness=2,
        )
        self.result_card.pack(fill="both", expand=True)
        self.transmission_label = self._label(
            self.result_card, text="OUTPUT TERMINAL  /  RANDOM SIGNAL",
            role="accent", font=("Courier", 9, "bold"),
        )
        self.transmission_label.pack(anchor="w", padx=20, pady=(16, 0))
        self.result = self._label(
            self.result_card,
            text="Awaiting a perfectly unnecessary idea.", role="card_ink",
            font=("TkDefaultFont", 20), wraplength=560, justify="center",
        )
        self.result.pack(expand=True, fill="both", padx=36, pady=28)
        self.result.bind("<Configure>", self._resize_result_text)

        lists_frame = self._frame(self.root)
        lists_frame.pack(fill="x", pady=(12, 0))
        lists_frame.columnconfigure(0, weight=1)

        history_frame = self._frame(lists_frame)
        history_frame.grid(row=0, column=0, sticky="nsew")
        history_header = self._frame(history_frame)
        history_header.pack(fill="x", pady=(0, 6))
        self._label(
            history_header, text="Recent nonsense", font=("TkDefaultFont", 10, "bold"),
        ).pack(side="left")
        self._button(
            history_header, "Clear", self.clear_history, role="soft",
            padx=8, pady=3, font=("TkDefaultFont", 8),
        ).pack(side="right")
        self.history = self._track(
            tk.Listbox(
                history_frame, height=4, exportselection=False, activestyle="none",
                relief="flat", highlightthickness=1, font=("TkDefaultFont", 10),
            ),
            "listbox",
        )
        self.history.pack(fill="x")
        self.history.bind("<<ListboxSelect>>", self._show_selected)

        self.status = tk.StringVar(value="The Department is ready for absolutely no emergencies.")
        self._label(
            self.root, textvariable=self.status, role="muted",
            font=("TkDefaultFont", 10),
        ).pack(pady=(4, 16))
        self._label(
            self.root, text="Enter · generate     Ctrl+C · copy result",
            role="muted", font=("TkDefaultFont", 9),
        ).pack(pady=(0, 12))

    def _combobox(self, parent, variable, values, **kwargs):
        return self._track(
            ttk.Combobox(
                parent, textvariable=variable, values=values,
                state="readonly", style="Funny.TCombobox", **kwargs,
            ),
            "combobox",
        )

    def _apply_theme(self, _event=None):
        self.theme = THEMES[self.theme_name.get()]
        retro = self.theme_name.get() == "Retro arcade"
        self.root.configure(bg=self.theme["background"])
        for widget, role in self.theme_targets:
            if role == "background":
                widget.configure(bg=self.theme["background"])
            elif role == "card":
                widget.configure(
                    bg=self.theme["card"],
                    highlightbackground=self.theme["border"],
                    highlightcolor=self.theme["border"],
                )
            elif role == "result":
                widget.configure(bg=self.theme["card"], highlightbackground=self.theme["border"])
            elif role == "ink":
                widget.configure(bg=self.theme["background"], fg=self.theme["ink"])
            elif role == "muted":
                widget.configure(bg=self.theme["background"], fg=self.theme["muted"])
            elif role == "accent":
                widget.configure(bg=self.theme["background"], fg=self.theme["accent"])
            elif role == "card_ink":
                widget.configure(bg=self.theme["card"], fg=self.theme["ink"])
            elif role == "primary":
                widget.configure(
                    bg=self.theme["accent"], fg=self._contrast_text(self.theme["accent"]),
                    activebackground=self.theme["accent_hover"],
                    activeforeground=self._contrast_text(self.theme["accent_hover"]),
                    relief="ridge" if retro else "flat",
                    bd=3 if retro else 0,
                )
            elif role == "soft":
                widget.configure(
                    bg=self.theme["soft"], fg=self._contrast_text(self.theme["soft"]),
                    activebackground=self.theme["soft_hover"],
                    activeforeground=self._contrast_text(self.theme["soft_hover"]),
                    relief="ridge" if retro else "flat",
                    bd=2 if retro else 0,
                )
            elif role == "listbox":
                widget.configure(
                    bg=self.theme["card"], fg=self.theme["ink"],
                    selectbackground=self.theme["soft"],
                    selectforeground=self._contrast_text(self.theme["soft"]),
                    highlightbackground=self.theme["border"],
                )
            elif role == "combobox":
                widget.configure(style="Funny.TCombobox")
            elif role == "dice":
                widget.configure(bg=self.theme["background"])

        for name, button in self.theme_buttons.items():
            palette = THEMES[name]
            selected = name == self.theme_name.get()
            button.configure(
                text=f"✓  {name}" if selected else name,
                bg=palette["accent"], fg=self._contrast_text(palette["accent"]),
                activebackground=palette["accent_hover"],
                activeforeground=self._contrast_text(palette["accent_hover"]),
                relief="sunken" if selected and not retro else ("ridge" if retro else ("sunken" if selected else "flat")),
                bd=3 if retro else (2 if selected else 0),
                highlightthickness=1 if selected else 0,
                highlightbackground=self.theme["ink"],
                font=("Courier", 9, "bold") if retro else ("TkDefaultFont", 9, "bold"),
            )

        retro_font = ("Courier", 24, "bold")
        normal_font = ("TkDefaultFont", 24, "bold")
        self.title_label.configure(
            font=("Courier", 20, "bold") if retro else ("TkDefaultFont", 20, "bold"),
            fg=self.theme["ink"],
            text="THE WEIRDO GENERATION UNIT" if retro else "A tiny machine for unlikely words",
        )
        self.brand_label.configure(
            font=("Courier", 12, "bold") if retro else ("TkDefaultFont", 12, "bold"),
            text="NONSENSE STUDIO // NS-86" if retro else "NONSENSE STUDIO",
        )
        self.transmission_label.configure(
            font=("Courier", 9, "bold") if retro else ("TkDefaultFont", 9, "bold"),
            text="OUTPUT TERMINAL  /  RANDOM SIGNAL" if retro else "RESULT",
        )
        self.result.configure(
            font=("Courier", 21, "bold") if retro else ("TkDefaultFont", 22),
        )
        self.generate_button.configure(
            text="▶  ROLL THE DICE" if retro else "▶  GENERATE",
            font=("Courier", 11, "bold") if retro else ("TkDefaultFont", 11, "bold"),
        )
        self.result_card.configure(
            highlightthickness=3 if retro else 1,
            highlightbackground=self.theme["border"],
            highlightcolor=self.theme["border"],
        )
        self._draw_dice()

        style = ttk.Style(self.root)
        style.configure(
            "Funny.TCombobox",
            fieldbackground=self.theme["card"], background=self.theme["soft"],
            foreground=self.theme["ink"], arrowcolor=self.theme["accent"], padding=8,
        )
        style.map(
            "Funny.TCombobox",
            fieldbackground=[("readonly", self.theme["card"]), ("disabled", self.theme["background"])],
            foreground=[("disabled", self.theme["muted"])],
        )

    def _select_theme(self, name):
        self.theme_name.set(name)
        self._apply_theme()
        try:
            SETTINGS_FILE.write_text(
                json.dumps({"theme": name}, indent=2) + "\n",
                encoding="utf-8",
            )
        except OSError as error:
            messagebox.showerror("Couldn't save theme", str(error), parent=self.root)

    def _load_theme(self) -> str:
        try:
            settings = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return "Retro arcade"
        except (OSError, json.JSONDecodeError) as error:
            messagebox.showwarning(
                "Couldn't load saved theme",
                f"Using the default theme instead.\n\n{error}",
                parent=self.root,
            )
            return "Retro arcade"
        theme = settings.get("theme") if isinstance(settings, dict) else None
        return theme if theme in THEMES else "Retro arcade"

    def _resize_result_text(self, event):
        self.result.configure(wraplength=max(240, event.width - 64))

    def _generate_from_keyboard(self, _event=None):
        self.generate()
        return "break"

    def _copy_from_keyboard(self, _event=None):
        self.copy_result()
        return "break"

    def _present_result(self, text):
        if self.draw_job is not None:
            self.root.after_cancel(self.draw_job)
            self.draw_job = None
        self._set_output_label(False)
        if self.result_job is not None:
            self.root.after_cancel(self.result_job)
            self.result_job = None
        self.result.configure(text="")
        self._type_result(text, 0)

    def _set_output_label(self, drawing):
        if drawing:
            text = "SHUFFLING POSSIBILITIES  /  DRAW IN PROGRESS"
        else:
            text = (
                "OUTPUT TERMINAL  /  RANDOM SIGNAL"
                if self.theme_name.get() == "Retro arcade" else "RESULT"
            )
        self.transmission_label.configure(text=text)

    def _draw_dice(self, progress=None):
        canvas = self.dice_canvas
        canvas.delete("all")
        pip_layout = {
            1: [(0, 0)],
            2: [(-1, -1), (1, 1)],
            3: [(-1, -1), (0, 0), (1, 1)],
            4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
            5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
            6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)],
        }

        def rounded_points(vertices, radius):
            points = []
            for index, vertex in enumerate(vertices):
                previous = vertices[index - 1]
                following = vertices[(index + 1) % len(vertices)]
                to_previous = (previous[0] - vertex[0], previous[1] - vertex[1])
                to_following = (following[0] - vertex[0], following[1] - vertex[1])
                previous_length = math.hypot(*to_previous)
                following_length = math.hypot(*to_following)
                cut = min(radius, previous_length / 3, following_length / 3)
                start = (
                    vertex[0] + to_previous[0] / previous_length * cut,
                    vertex[1] + to_previous[1] / previous_length * cut,
                )
                end = (
                    vertex[0] + to_following[0] / following_length * cut,
                    vertex[1] + to_following[1] / following_length * cut,
                )
                for step in range(5):
                    progress = step / 4
                    inverse = 1 - progress
                    points.append((
                        inverse * inverse * start[0] + 2 * inverse * progress * vertex[0] + progress * progress * end[0],
                        inverse * inverse * start[1] + 2 * inverse * progress * vertex[1] + progress * progress * end[1],
                    ))
            return [coordinate for point in points for coordinate in point]

        bounce = 0
        rotation = 0
        face = self.dice_value
        if progress is not None:
            progress = min(1.0, max(0.0, progress))
            eased = 1 - (1 - progress) ** 2
            rotation = math.tau * 2 * eased
            bounce = abs(math.sin(progress * math.pi * 8)) * (1 - progress) * 5
            if progress < 1:
                face = int(progress * 80) % 6 + 1

        center_x, center_y = 42, 37 - bounce
        half_side = 23
        cos_rotation, sin_rotation = math.cos(rotation), math.sin(rotation)

        def rotate(x, y):
            return (
                center_x + x * cos_rotation - y * sin_rotation,
                center_y + x * sin_rotation + y * cos_rotation,
            )

        canvas.create_oval(
            19 + bounce, 68, 65 - bounce, 77,
            fill=self.theme["border"], outline="",
        )
        corners = [
            rotate(-half_side, -half_side),
            rotate(half_side, -half_side),
            rotate(half_side, half_side),
            rotate(-half_side, half_side),
        ]
        canvas.create_polygon(
            *rounded_points(corners, 8),
            fill=self.theme["accent"], outline=self.theme["accent_hover"], width=2,
        )
        pip_color = self._contrast_text(self.theme["accent"])
        for column, row in pip_layout[face]:
            pip_x, pip_y = rotate(column * 9, row * 9)
            radius = 3.2
            canvas.create_oval(
                pip_x - radius, pip_y - radius,
                pip_x + radius, pip_y + radius,
                fill=pip_color, outline="",
            )

    def _lucky_draw(self, mode, result):
        if self.result_job is not None:
            self.root.after_cancel(self.result_job)
            self.result_job = None
        if self.draw_job is not None:
            self.root.after_cancel(self.draw_job)
            self.draw_job = None

        self.dice_value = random.randint(1, 6)
        previews = [self._draw_candidate(mode) for _ in range(80)]
        self._set_output_label(True)
        self.status.set("Shuffling the possibilities...")
        self.result.configure(text="✦  SHUFFLING  ✦")
        self._draw_step(previews, result, mode, 0)

    def _draw_step(self, previews, result, mode, position):
        if position >= len(previews):
            self.result.configure(text=result)
            self._draw_dice(1)
            self._set_output_label(False)
            self.status.set(
                f"{mode} generated. Dice landed on {self.dice_value}."
            )
            self.draw_job = None
            return

        self.result.configure(text=previews[position])
        self._draw_dice((position + 1) / len(previews))
        delay = 18 + position // 5
        self.draw_job = self.root.after(
            delay, self._draw_step, previews, result, mode, position + 1,
        )

    def _draw_candidate(self, mode):
        if mode == "Excuse":
            return random.choice(EXCUSES[self.category.get()])
        if mode == "Dad joke":
            return random.choice(JOKES)
        if mode == "Silly fortune":
            return random.choice(FORTUNES)
        if mode == "Gentle roast":
            return random.choice(ROASTS)
        if mode == "Tiny compliment":
            return random.choice(COMPLIMENTS)
        return (
            f"BREAKING: {random.choice(HEADLINE_SUBJECTS)} "
            f"{random.choice(HEADLINE_ACTIONS)} "
            f"{random.choice(HEADLINE_PLACES)}."
        )

    def _type_result(self, text, position):
        if position >= len(text):
            self.result_job = None
            return
        next_position = min(position + 3, len(text))
        self.result.configure(text=text[:next_position])
        self.result_job = self.root.after(12, self._type_result, text, next_position)

    def _pick(self, items, pool):
        previous = self.last_by_pool.get(pool)
        choices = [item for item in items if item != previous] or items
        result = random.choice(choices)
        self.last_by_pool[pool] = result
        return result

    def generate(self):
        mode = self.mode.get()
        if mode == "Surprise me":
            mode = self._pick(MODES[:-1], "surprise mode")

        if mode == "Excuse":
            category = self.category.get()
            result = self._pick(EXCUSES[category], f"excuse: {category}")
        elif mode == "Dad joke":
            result = self._pick(JOKES, mode)
        elif mode == "Silly fortune":
            result = self._pick(FORTUNES, mode)
        elif mode == "Gentle roast":
            result = self._pick(ROASTS, mode)
        elif mode == "Tiny compliment":
            result = self._pick(COMPLIMENTS, mode)
        else:
            result = (
                f"BREAKING: {self._pick(HEADLINE_SUBJECTS, 'headline subject')} "
                f"{self._pick(HEADLINE_ACTIONS, 'headline action')} "
                f"{self._pick(HEADLINE_PLACES, 'headline place')}."
            )

        self.current_result = result
        self._lucky_draw(mode, result)
        self.history_items.insert(0, {"mode": mode, "text": result})
        self.history_items = self.history_items[:5]
        self.history.delete(0, "end")
        for item in self.history_items:
            label = f"{item['mode']}  ·  {item['text']}"
            self.history.insert("end", label[:48] + ("…" if len(label) > 48 else ""))
        self.history.selection_clear(0, "end")
        self.history.selection_set(0)

    def _update_category_state(self, _event=None):
        state = "readonly" if self.mode.get() == "Excuse" else "disabled"
        self.category_picker.configure(state=state)

    def _show_selected(self, _event=None):
        selection = self.history.curselection()
        if selection:
            self.current_result = self.history_items[selection[0]]["text"]
            self._present_result(self.current_result)

    def clear_history(self):
        self.history_items.clear()
        self.history.delete(0, "end")
        self.status.set("Recent nonsense cleared.")

    def copy_result(self):
        if self.current_result is None:
            self.status.set("Generate something first. Even nonsense needs a beginning.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.current_result)
        self.status.set("Copied. Your clipboard is now slightly more ridiculous.")


def main():
    root = tk.Tk()
    NonsenseStudio(root)
    root.mainloop()


if __name__ == "__main__":
    main()
