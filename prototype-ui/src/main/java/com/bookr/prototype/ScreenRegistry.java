package com.bookr.prototype;

import java.util.List;

public final class ScreenRegistry {
    private ScreenRegistry() {
    }

    public static List<ScreenSpec> all() {
        return List.of(
                new ScreenSpec(1, "Startup Loading", "startup_loading"),
                new ScreenSpec(2, "Login", "login"),
                new ScreenSpec(3, "Register", "register"),
                new ScreenSpec(4, "Password Reset", "password_reset"),
                new ScreenSpec(5, "Profile / Account Settings", "profile_account_settings"),
                new ScreenSpec(6, "Dashboard", "dashboard"),
                new ScreenSpec(7, "Upload Textbook", "upload_textbook"),
                new ScreenSpec(8, "Processing Progress", "processing_progress"),
                new ScreenSpec(9, "Processing Failed", "processing_failed"),
                new ScreenSpec(10, "Book Details / Continue Study", "book_details_continue_study"),
                new ScreenSpec(11, "Main PDF Reader", "main_pdf_reader"),
                new ScreenSpec(12, "Auto-Generated Index", "auto_generated_index"),
                new ScreenSpec(13, "Text Selection Context Menu", "text_selection_context_menu"),
                new ScreenSpec(14, "Search Inside Book", "search_inside_book"),
                new ScreenSpec(15, "Image / Diagram / Table Viewer", "image_diagram_table_viewer"),
                new ScreenSpec(16, "AI Explain", "ai_explain"),
                new ScreenSpec(17, "AI Ask Chat", "ai_ask_chat"),
                new ScreenSpec(18, "AI Summarize", "ai_summarize"),
                new ScreenSpec(19, "Quiz Generation Setup", "quiz_generation_setup"),
                new ScreenSpec(20, "Quiz Taking", "quiz_taking"),
                new ScreenSpec(21, "Quiz Results / Grading", "quiz_results_grading"),
                new ScreenSpec(22, "Generate Visual", "generate_visual"),
                new ScreenSpec(23, "AI Context Scope Selection", "ai_context_scope_selection"),
                new ScreenSpec(24, "Notifications Panel", "notifications_panel"),
                new ScreenSpec(25, "Settings", "settings"),
                new ScreenSpec(26, "Empty States", "empty_states"),
                new ScreenSpec(27, "Library", "library"),
                new ScreenSpec(28, "Recent Books", "recent_books"),
                new ScreenSpec(29, "Dropdown Menu", "dropdown_menu")
        );
    }
}
