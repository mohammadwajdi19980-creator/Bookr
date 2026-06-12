package com.bookr.prototype;

import com.bookr.prototype.screens.BookrScreens;
import com.bookr.prototype.ui.BookrUi;
import java.io.*;

import javax.swing.*;
import java.awt.*;

public class BookrPrototypeApp extends JFrame {
    public static final int WIDTH = 1600;
    public static final int HEIGHT = 900;

    private static BookrPrototypeApp instance;

    public static BookrPrototypeApp getInstance() {
        return instance;
    }

    public void selectScreen(int screenNumber) {
        var screens = ScreenRegistry.all();
        for (var spec : screens) {
            if (spec.number() == screenNumber) {
                cardLayout.show(cardPanel, spec.slug());
                break;
            }
        }
    }

    private JPanel cardPanel;
    private CardLayout cardLayout;

    public BookrPrototypeApp() {
        instance = this;
        setTitle("Bookr");
        setSize(WIDTH, HEIGHT);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        // Load persisted data
        BookrData.getInstance();

        // Card Panel - takes up full window space
        cardLayout = new CardLayout();
        cardPanel = new JPanel(cardLayout);

        var screens = ScreenRegistry.all();
        for (var spec : screens) {
            cardPanel.add(BookrScreens.create(spec), spec.slug());
        }

        add(cardPanel);

        // Select the startup loading screen (Screen 1) by default
        selectScreen(1);
    }

    private static Process pythonProcess;

    private static void startMicroservices() {
        new Thread(() -> {
            try {
                // Determine the correct script path based on current working directory
                String scriptPath = "processing-service/app.py";
                if (!new File(scriptPath).exists()) {
                    scriptPath = "../processing-service/app.py";
                }
                
                if (new File(scriptPath).exists()) {
                    // Try to start the Python Flask microservice
                    ProcessBuilder pb = new ProcessBuilder("python", scriptPath, "5050");
                    pb.redirectErrorStream(true);
                    pythonProcess = pb.start();
                    System.out.println("Started Python processing microservice process in background.");

                    // Keep reading the process output stream to prevent locking
                    try (var br = new BufferedReader(new InputStreamReader(pythonProcess.getInputStream()))) {
                        String line;
                        while ((line = br.readLine()) != null) {
                            System.out.println("[Python Service] " + line);
                        }
                    }

                    int exitCode = pythonProcess.waitFor();
                    if (exitCode != 0) {
                        System.err.println("Python microservice exited with code " + exitCode + ". Starting Java fallback microservice...");
                        com.bookr.prototype.service.ProcessingService.startService(5050);
                    }
                } else {
                    System.out.println("Python script not found. Starting Java fallback microservice...");
                    com.bookr.prototype.service.ProcessingService.startService(5050);
                }
            } catch (Exception e) {
                System.err.println("Could not auto-start Python microservice: " + e.getMessage() + ". Starting Java fallback microservice...");
                // Start Java microservice fallback on the same port
                com.bookr.prototype.service.ProcessingService.startService(5050);
            }
        }).start();

        Runtime.getRuntime().addShutdownHook(new Thread(() -> {
            if (pythonProcess != null) {
                pythonProcess.destroy();
                System.out.println("Destroyed Python microservice.");
            }
            com.bookr.prototype.service.ProcessingService.stopService();
        }));
    }

    public static void main(String[] args) {
        // Start background PDF processing microservice
        startMicroservices();

        SwingUtilities.invokeLater(() -> {
            try {
                UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
            } catch (Exception ignored) {
            }
            new BookrPrototypeApp().setVisible(true);
        });
    }
}
