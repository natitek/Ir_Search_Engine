
import customtkinter as ctk
import tkinter as tk

from search import load_json, search


# -----------------------------
# APPLICATION SETTINGS
# -----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class ReporterSearchApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("The Reporter | Search")
        self.geometry("1100x750")
        self.minsize(850, 600)

        self.documents = load_json("processed_articles.json")
        self.inverted_index = load_json("inverted_index.json")
        self.tfidf_weights = load_json("tfidf_weights.json")

        self.configure(fg_color="#111318")

        self.create_header()
        self.create_search_section()
        self.create_results_section()

    # -----------------------------
    # HEADER
    # -----------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.pack(fill="x", padx=45, pady=(30, 10))

        ctk.CTkLabel(
            header,
            text="THE REPORTER",
            font=("Arial", 25, "bold"),
            text_color="#FFFFFF"
        ).pack(side="left")

        ctk.CTkLabel(
            header,
            text="ETHIOPIA NEWS ARCHIVE",
            font=("Arial", 11),
            text_color="#888888"
        ).pack(side="left", padx=15, pady=(8, 0))

    # -----------------------------
    # SEARCH SECTION
    # -----------------------------

    def create_search_section(self):

        section = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        section.pack(fill="x", padx=45, pady=(65, 25))

        ctk.CTkLabel(
            section,
            text="Find what you're looking for.",
            font=("Arial", 28, "bold"),
            text_color="white"
        ).pack(anchor="w", pady=(0, 8))

        ctk.CTkLabel(
            section,
            text="Search through The Reporter Ethiopia's news archive.",
            font=("Arial", 13),
            text_color="#999999"
        ).pack(anchor="w", pady=(0, 22))

        search_row = ctk.CTkFrame(
            section,
            fg_color="#20232B",
            corner_radius=12
        )
        search_row.pack(fill="x")

        self.search_entry = ctk.CTkEntry(
            search_row,
            placeholder_text="Enter keywords...",
            height=55,
            font=("Arial", 16),
            border_width=0,
            fg_color="transparent",
            text_color="white",
            placeholder_text_color="#777777"
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(18, 5)
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.perform_search()
        )

        self.search_button = ctk.CTkButton(
            search_row,
            text="Search",
            width=110,
            height=42,
            corner_radius=8,
            font=("Arial", 14, "bold"),
            command=self.perform_search
        )
        self.search_button.pack(
            side="right",
            padx=8,
            pady=7
        )

    # -----------------------------
    # RESULTS SECTION
    # -----------------------------

    def create_results_section(self):

        self.results_header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.results_header.pack(
            fill="x",
            padx=45,
            pady=(10, 12)
        )

        self.results_label = ctk.CTkLabel(
            self.results_header,
            text="Ready to search",
            font=("Arial", 13),
            text_color="#999999"
        )
        self.results_label.pack(side="left")

        self.results_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )
        self.results_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 20)
        )

    # -----------------------------
    # PERFORM SEARCH
    # -----------------------------

    def perform_search(self):

        query = self.search_entry.get().strip()

        if not query:
            return

        self.search_button.configure(
            state="disabled",
            text="Searching..."
        )

        self.update_idletasks()

        try:

            results = search(
                query,
                self.documents,
                self.inverted_index,
                self.tfidf_weights,
                limit=20
            )

            self.display_results(results, query)

        except Exception as error:

            self.results_label.configure(
                text=f"Search error: {error}"
            )

        finally:

            self.search_button.configure(
                state="normal",
                text="Search"
            )

    # -----------------------------
    # DISPLAY RESULTS
    # -----------------------------

    def display_results(self, results, query):

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        count = len(results)

        self.results_label.configure(
            text=f"{count} results found for \"{query}\""
        )

        if not results:

            ctk.CTkLabel(
                self.results_frame,
                text="No matching articles found.",
                font=("Arial", 17),
                text_color="#999999"
            ).pack(pady=50)

            return

        for result in results:

            self.create_result_card(
                result,
                result["score"]
            )

    # -----------------------------
    # RESULT CARD
    # -----------------------------

    def create_result_card(self, article, score):

        card = ctk.CTkFrame(
            self.results_frame,
            fg_color="#1B1E26",
            corner_radius=10,
            border_width=1,
            border_color="#292D37"
        )

        card.pack(
            fill="x",
            padx=8,
            pady=7
        )

        content = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        content.pack(
            fill="x",
            padx=20,
            pady=16
        )

        title = article.get("title", "Untitled article")

        ctk.CTkLabel(
            content,
            text=title,
            font=("Arial", 17, "bold"),
            text_color="#75AFFF",
            anchor="w",
            justify="left",
            wraplength=850
        ).pack(fill="x", pady=(0, 8))

        metadata = (
            f'{article.get("date", "Unknown date")}  ·  '
            f'{article.get("author", "Unknown author")}'
        )

        ctk.CTkLabel(
            content,
            text=metadata,
            font=("Arial", 11),
            text_color="#888888",
            anchor="w"
        ).pack(fill="x", pady=(0, 10))

        text = article.get("content", "")

        snippet = " ".join(text.split())[:260]

        if len(text) > 260:
            snippet += "..."

        ctk.CTkLabel(
            content,
            text=snippet,
            font=("Arial", 12),
            text_color="#BBBBBB",
            anchor="w",
            justify="left",
            wraplength=850
        ).pack(fill="x", pady=(0, 12))

        footer = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )
        footer.pack(fill="x")

        ctk.CTkLabel(
            footer,
            text=f"Relevance: {score * 100:.2f}%",
            font=("Arial", 11),
            text_color="#69C69B"
        ).pack(side="left")

        ctk.CTkButton(
            footer,
            text="Read article →",
            width=120,
            height=30,
            fg_color="#293D5B",
            hover_color="#36577F",
            command=lambda a=article: self.open_article(a)
        ).pack(side="right")

    # -----------------------------
    # ARTICLE VIEWER
    # -----------------------------

    def open_article(self, article):

        window = ctk.CTkToplevel(self)

        window.title(article.get("title", "Article"))
        window.geometry("850x650")
        window.transient(self)

        window.grid_columnconfigure(0, weight=1)
        window.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(
            window,
            text=article.get("title", "Untitled"),
            font=("Arial", 22, "bold"),
            wraplength=780,
            justify="left"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=25,
            pady=(25, 10)
        )

        metadata = (
            f'{article.get("date", "")}  ·  '
            f'{article.get("author", "")}'
        )

        ctk.CTkLabel(
            window,
            text=metadata,
            font=("Arial", 12),
            text_color="#999999"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=25,
            pady=(0, 15)
        )

        text_box = ctk.CTkTextbox(
            window,
            font=("Arial", 14),
            wrap="word",
            fg_color="#191C23",
            text_color="#DDDDDD"
        )

        text_box.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=25,
            pady=(0, 15)
        )

        text_box.insert(
            "1.0",
            article.get("content", "No article content available.")
        )

        text_box.configure(state="disabled")

        url = article.get("url", "")

        if url:
            ctk.CTkButton(
                window,
                text="Open original article",
                command=lambda: __import__("webbrowser").open(url)
            ).grid(
                row=3,
                column=0,
                sticky="e",
                padx=25,
                pady=(0, 20)
            )


# -----------------------------
# RUN APPLICATION
# -----------------------------

if __name__ == "__main__":

    app = ReporterSearchApp()
    app.mainloop()
