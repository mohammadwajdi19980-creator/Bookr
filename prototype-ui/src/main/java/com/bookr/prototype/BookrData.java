package com.bookr.prototype;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;

public final class BookrData {
    private static final String DIR_PATH = System.getProperty("user.home") + "/.bookr";
    private static final String FILE_PATH = DIR_PATH + "/data.json";
    private static BookrData instance;

    public static synchronized BookrData getInstance() {
        if (instance == null) {
            instance = new BookrData();
            instance.load();
        }
        return instance;
    }

    // Database fields
    public String selectedAiProvider = "Google Gemini";
    public String geminiApiKey = "";
    public String openaiApiKey = "";
    public String anthropicApiKey = "";
    public String geminiApiUrl = "https://generativelanguage.googleapis.com";
    public String openaiApiUrl = "https://api.openai.com";
    public String anthropicApiUrl = "https://api.anthropic.com";
    public boolean useProcessingService = true; // Enabled by default to make it functional out of the box!
    public String processingServiceUrl = "http://127.0.0.1:5050";
    public String aiMode = "Balanced (Recommended)";
    public String defaultOpenBehavior = "Open to last opened page";
    public boolean useTextbookOnlyResponse = true;
    public boolean rememberMe = false;
    public String rememberMeUsername = "";

    public List<User> users = new ArrayList<>();
    public List<Book> books = new ArrayList<>();
    public List<QuizRecord> quizRecords = new ArrayList<>();
    public List<NotificationItem> notifications = new ArrayList<>();
    
    // Active session details
    private transient User currentUser;
    private transient Book currentBook;

    private BookrData() {
    }

    public static class User {
        public String username;
        public String password;
        public String fullName;
        public String securityAnswer;

        public User(String username, String password, String fullName, String securityAnswer) {
            this.username = username;
            this.password = password;
            this.fullName = fullName;
            this.securityAnswer = securityAnswer;
        }
    }

    public static class OutlineItem {
        public String title;
        public int pageNumber;

        public OutlineItem(String title, int pageNumber) {
            this.title = title;
            this.pageNumber = pageNumber;
        }
    }

    public static class Book {
        public String id;
        public String title;
        public String filePath;
        public int pageCount;
        public String lastOpened;
        public double progress;
        public int lastOpenedPage;
        public String lastStudiedTopic;
        public String status; // "Processed", "Processing", "Failed"
        public String coverColorHex; // e.g., "#DBEAFE"
        public List<OutlineItem> outline = new ArrayList<>();

        public Book(String id, String title, String filePath, int pageCount, String lastOpened, double progress, int lastOpenedPage, String lastStudiedTopic, String status, String coverColorHex) {
            this.id = id;
            this.title = title;
            this.filePath = filePath;
            this.pageCount = pageCount;
            this.lastOpened = lastOpened;
            this.progress = progress;
            this.lastOpenedPage = lastOpenedPage;
            this.lastStudiedTopic = lastStudiedTopic;
            this.status = status;
            this.coverColorHex = coverColorHex;
        }
    }

    public static class QuizRecord {
        public String bookTitle;
        public int score;
        public int totalQuestions;
        public String timeSpent;
        public double accuracy;
        public String evaluation;
        public String timestamp;

        public QuizRecord(String bookTitle, int score, int totalQuestions, String timeSpent, double accuracy, String evaluation, String timestamp) {
            this.bookTitle = bookTitle;
            this.score = score;
            this.totalQuestions = totalQuestions;
            this.timeSpent = timeSpent;
            this.accuracy = accuracy;
            this.evaluation = evaluation;
            this.timestamp = timestamp;
        }
    }

    public static class NotificationItem {
        public String id;
        public String title;
        public String message;
        public String timestamp;
        public String type; // "alert", "success", "info"
        public boolean unread;

        public NotificationItem(String id, String title, String message, String timestamp, String type, boolean unread) {
            this.id = id;
            this.title = title;
            this.message = message;
            this.timestamp = timestamp;
            this.type = type;
            this.unread = unread;
        }
    }

    public synchronized void load() {
        File file = new File(FILE_PATH);
        if (!file.exists()) {
            initDefaultData();
            save();
            return;
        }

        try (Reader reader = new InputStreamReader(new FileInputStream(file), StandardCharsets.UTF_8)) {
            Gson gson = new Gson();
            BookrData data = gson.fromJson(reader, BookrData.class);
            if (data != null) {
                this.selectedAiProvider = data.selectedAiProvider == null ? "Google Gemini" : data.selectedAiProvider;
                this.geminiApiKey = data.geminiApiKey == null ? "" : data.geminiApiKey;
                this.openaiApiKey = data.openaiApiKey == null ? "" : data.openaiApiKey;
                this.anthropicApiKey = data.anthropicApiKey == null ? "" : data.anthropicApiKey;
                this.geminiApiUrl = data.geminiApiUrl == null || data.geminiApiUrl.isEmpty() ? "https://generativelanguage.googleapis.com" : data.geminiApiUrl;
                this.openaiApiUrl = data.openaiApiUrl == null || data.openaiApiUrl.isEmpty() ? "https://api.openai.com" : data.openaiApiUrl;
                this.anthropicApiUrl = data.anthropicApiUrl == null || data.anthropicApiUrl.isEmpty() ? "https://api.anthropic.com" : data.anthropicApiUrl;
                this.useProcessingService = data.useProcessingService;
                this.processingServiceUrl = data.processingServiceUrl == null || data.processingServiceUrl.isEmpty() ? "http://127.0.0.1:5050" : data.processingServiceUrl;
                this.aiMode = data.aiMode == null ? "Balanced (Recommended)" : data.aiMode;
                this.defaultOpenBehavior = data.defaultOpenBehavior == null ? "Open to last opened page" : data.defaultOpenBehavior;
                this.useTextbookOnlyResponse = data.useTextbookOnlyResponse;
                this.rememberMe = data.rememberMe;
                this.rememberMeUsername = data.rememberMeUsername == null ? "" : data.rememberMeUsername;
                this.users = data.users == null ? new ArrayList<>() : data.users;
                this.books = data.books == null ? new ArrayList<>() : data.books;
                this.quizRecords = data.quizRecords == null ? new ArrayList<>() : data.quizRecords;
                this.notifications = data.notifications == null ? new ArrayList<>() : data.notifications;

                // Handle auto-login
                if (this.rememberMe && !this.rememberMeUsername.isEmpty()) {
                    for (User u : this.users) {
                        if (u.username.equalsIgnoreCase(this.rememberMeUsername)) {
                            this.currentUser = u;
                            break;
                        }
                    }
                }
            }
        } catch (Exception e) {
            System.err.println("Failed to load BookrData: " + e.getMessage());
            initDefaultData();
            save();
        }
    }

    public synchronized void save() {
        File dir = new File(DIR_PATH);
        if (!dir.exists()) {
            dir.mkdirs();
        }

        try (Writer writer = new OutputStreamWriter(new FileOutputStream(FILE_PATH), StandardCharsets.UTF_8)) {
            Gson gson = new GsonBuilder().setPrettyPrinting().create();
            gson.toJson(this, writer);
        } catch (Exception e) {
            System.err.println("Failed to save BookrData: " + e.getMessage());
        }
    }

    private void initDefaultData() {
        // Initialize default user
        users.add(new User("student", "student123", "Student", "Library"));

        // Initialize default textbooks
        books.add(new Book("1", "Data Structures and Algorithms", "", 450, "May 12, 2026", 0.45, 128, "Hash Tables", "Processed", "#DBEAFE"));
        books.add(new Book("2", "Discrete Mathematics", "", 320, "May 10, 2026", 0.30, 42, "Relations and Functions", "Processed", "#E0F2FE"));
        books.add(new Book("3", "Operating Systems Concepts", "", 600, "May 9, 2026", 0.80, 64, "Process Scheduling", "Processed", "#DCFCE7"));
        books.add(new Book("4", "Database System Concepts", "", 520, "May 8, 2026", 0.25, 97, "Normalization", "Processed", "#FEF3C7"));
        books.add(new Book("5", "Computer Networks", "", 410, "May 7, 2026", 0.10, 33, "TCP/IP Model", "Processing", "#F3F4F6"));
        books.add(new Book("6", "Software Engineering", "", 380, "May 6, 2026", 0.70, 51, "Requirements Elicitation", "Processed", "#FBCFE8"));

        // Add default book outlines
        for (Book b : books) {
            b.outline.add(new OutlineItem("Chapter 1: Introduction", 1));
            b.outline.add(new OutlineItem("Chapter 2: Fundamental Concepts", 25));
            b.outline.add(new OutlineItem("Chapter 3: Advanced Structure", 80));
            b.outline.add(new OutlineItem("Chapter 4: Algorithms & Performance", 150));
            b.outline.add(new OutlineItem("Chapter 5: Key Operations", 220));
        }

        // Initialize default notification items
        notifications.add(new NotificationItem("1", "Textbook processing completed", "Data Structures and Algorithms is ready to study.", "Today, 10:24 AM", "success", true));
        notifications.add(new NotificationItem("2", "Processing failed", "Database Systems PDF extraction could not be completed.", "Today, 9:58 AM", "alert", true));
        notifications.add(new NotificationItem("3", "Quiz generated successfully", "Chapter 5 quiz is ready.", "Today, 9:30 AM", "info", true));

        // Initialize default quiz records
        quizRecords.add(new QuizRecord("Data Structures and Algorithms", 8, 10, "16:42", 0.80, "Passed", "Today, 10:10 AM"));
    }

    private boolean loggedOut = false;

    public synchronized User getCurrentUser() {
        return currentUser;
    }

    public synchronized void setCurrentUser(User user) {
        this.currentUser = user;
        if (user == null) {
            this.loggedOut = true;
            this.rememberMe = false;
            this.rememberMeUsername = "";
        } else {
            this.loggedOut = false;
        }
    }

    public synchronized Book getCurrentBook() {
        if (currentBook == null && !books.isEmpty()) {
            currentBook = books.get(0); // Default fallback session
        }
        return currentBook;
    }

    public synchronized void setCurrentBook(Book book) {
        this.currentBook = book;
    }

    public synchronized User authenticate(String username, String password) {
        for (User u : users) {
            if (u.username.equalsIgnoreCase(username) && u.password.equals(password)) {
                currentUser = u;
                return u;
            }
        }
        return null;
    }

    public synchronized boolean registerUser(String username, String password, String fullName, String securityAnswer) {
        for (User u : users) {
            if (u.username.equalsIgnoreCase(username)) {
                return false; // User already exists
            }
        }
        User newUser = new User(username, password, fullName, securityAnswer);
        users.add(newUser);
        currentUser = newUser;
        save();
        return true;
    }
}
