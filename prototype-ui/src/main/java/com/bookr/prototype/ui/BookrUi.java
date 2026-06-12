package com.bookr.prototype.ui;

import javax.swing.*;
import javax.swing.border.Border;
import javax.swing.border.EmptyBorder;
import javax.swing.border.LineBorder;
import java.awt.*;
import java.awt.event.FocusEvent;
import java.awt.event.FocusListener;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import com.bookr.prototype.BookrPrototypeApp;
import com.bookr.prototype.ScreenRegistry;
import com.bookr.prototype.BookrData;

public final class BookrUi {
    // Curated color palette
    public static final Color COLOR_BG = new Color(244, 247, 251);
    public static final Color COLOR_CARD = Color.WHITE;
    public static final Color COLOR_TEXT = new Color(16, 35, 63);
    public static final Color COLOR_MUTED = new Color(100, 116, 139);
    public static final Color COLOR_PRIMARY = new Color(37, 99, 235);
    public static final Color COLOR_SECONDARY = Color.WHITE;
    public static final Color COLOR_SECONDARY_TEXT = new Color(31, 61, 104);
    public static final Color COLOR_DANGER = new Color(220, 38, 38);
    public static final Color COLOR_BORDER = new Color(217, 226, 239);
    public static final Color COLOR_SOFT_PANEL = new Color(248, 251, 255);

    // Fonts
    public static final Font FONT_TITLE = new Font("Segoe UI", Font.BOLD, 36);
    public static final Font FONT_SCREEN_TITLE = new Font("Segoe UI", Font.BOLD, 24);
    public static final Font FONT_SECTION_TITLE = new Font("Segoe UI", Font.BOLD, 16);
    public static final Font FONT_BODY_BOLD = new Font("Segoe UI", Font.BOLD, 14);
    public static final Font FONT_BODY = new Font("Segoe UI", Font.PLAIN, 14);
    public static final Font FONT_SMALL = new Font("Segoe UI", Font.PLAIN, 12);

    private BookrUi() {
    }

    // Helper to load, scale, and return logo icon
    public static ImageIcon getLogo(int width, int height) {
        try {
            var resource = BookrUi.class.getResource("/com/bookr/prototype/logo.png");
            if (resource != null) {
                ImageIcon icon = new ImageIcon(resource);
                Image img = icon.getImage().getScaledInstance(width, height, Image.SCALE_SMOOTH);
                return new ImageIcon(img);
            }
        } catch (Exception e) {
            System.err.println("Could not load logo: " + e.getMessage());
        }
        return null;
    }

    public static JLabel label(String text, Font font, Color color) {
        JLabel label = new JLabel(text);
        label.setFont(font);
        label.setForeground(color);
        return label;
    }

    public static JButton primaryButton(String text) {
        JButton btn = new JButton(text);
        btn.setFont(FONT_BODY_BOLD);
        btn.setBackground(COLOR_PRIMARY);
        btn.setForeground(Color.BLACK);
        btn.setFocusPainted(false);
        btn.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_PRIMARY.darker(), 1, true),
                BorderFactory.createEmptyBorder(10, 20, 10, 20)
        ));
        btn.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        return btn;
    }

    public static JButton secondaryButton(String text) {
        JButton btn = new JButton(text);
        btn.setFont(FONT_BODY_BOLD);
        btn.setBackground(COLOR_SECONDARY);
        btn.setForeground(COLOR_SECONDARY_TEXT);
        btn.setFocusPainted(false);
        btn.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_BORDER, 1, true),
                BorderFactory.createEmptyBorder(9, 18, 9, 18)
        ));
        btn.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        return btn;
    }

    public static JButton dangerButton(String text) {
        JButton btn = new JButton(text);
        btn.setFont(FONT_BODY_BOLD);
        btn.setBackground(COLOR_DANGER);
        btn.setForeground(Color.BLACK);
        btn.setFocusPainted(false);
        btn.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_DANGER.darker(), 1, true),
                BorderFactory.createEmptyBorder(10, 20, 10, 20)
        ));
        btn.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        return btn;
    }

    public static JTextField placeholderField(String placeholder) {
        JTextField field = new JPlaceholderTextField(placeholder);
        field.setFont(FONT_BODY);
        field.setForeground(COLOR_TEXT);
        field.setBackground(Color.WHITE);
        field.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_BORDER, 1, true),
                BorderFactory.createEmptyBorder(10, 12, 10, 12)
        ));
        return field;
    }

    public static JPasswordField placeholderPasswordField(String placeholder) {
        JPasswordField field = new JPlaceholderPasswordField(placeholder);
        field.setFont(FONT_BODY);
        field.setForeground(COLOR_TEXT);
        field.setBackground(Color.WHITE);
        field.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_BORDER, 1, true),
                BorderFactory.createEmptyBorder(10, 12, 10, 12)
        ));
        return field;
    }

    public static JPanel cardPanel() {
        JPanel panel = new JPanel();
        panel.setBackground(COLOR_CARD);
        panel.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_BORDER, 1, true),
                new EmptyBorder(24, 24, 24, 24)
        ));
        return panel;
    }

    public static JPanel softPanel() {
        JPanel panel = new JPanel();
        panel.setBackground(COLOR_SOFT_PANEL);
        panel.setBorder(BorderFactory.createCompoundBorder(
                new LineBorder(COLOR_BORDER, 1, true),
                new EmptyBorder(18, 18, 18, 18)
        ));
        return panel;
    }

    public static JProgressBar progressBar(double progress) {
        JProgressBar bar = new JProgressBar(0, 100);
        bar.setValue((int) (progress * 100));
        bar.setStringPainted(false);
        bar.setForeground(COLOR_PRIMARY);
        bar.setBackground(new Color(232, 238, 247));
        bar.setBorder(new LineBorder(COLOR_BORDER, 1, true));
        bar.setPreferredSize(new Dimension(360, 12));
        return bar;
    }

    private static void showProfileMenu(Component invoker, int x, int y) {
        JPopupMenu menu = new JPopupMenu();
        menu.setBackground(Color.WHITE);
        menu.setBorder(BorderFactory.createLineBorder(COLOR_BORDER));

        // User info header inside popup
        JPanel header = new JPanel(new GridBagLayout());
        header.setBackground(Color.WHITE);
        header.setBorder(BorderFactory.createEmptyBorder(10, 15, 10, 15));
        GridBagConstraints hgbc = new GridBagConstraints();
        hgbc.gridx = 0;
        hgbc.gridy = 0;
        hgbc.anchor = GridBagConstraints.WEST;

        var curUser = BookrData.getInstance().getCurrentUser();
        String dispName = curUser != null ? curUser.fullName : "Student";
        String dispUser = curUser != null ? "@" + curUser.username : "@student";

        header.add(label(dispName, FONT_BODY_BOLD, COLOR_TEXT), hgbc);
        hgbc.gridy++;
        hgbc.insets = new Insets(2, 0, 0, 0);
        header.add(label(dispUser, FONT_SMALL, COLOR_MUTED), hgbc);

        menu.add(header);
        menu.addSeparator();

        // Dropdown actions mapping
        String[] items = {"Profile Settings", "General Settings", "Recent Books", "Log Out"};
        int[] targets = {5, 25, 28, 2};

        for (int i = 0; i < items.length; i++) {
            final int target = targets[i];
            JMenuItem menuItem = new JMenuItem(items[i]);
            menuItem.setFont(FONT_BODY);
            menuItem.setForeground(COLOR_TEXT);
            menuItem.setBackground(Color.WHITE);
            menuItem.setPreferredSize(new Dimension(180, 32));
            menuItem.setBorder(BorderFactory.createEmptyBorder(0, 15, 0, 15));
            menuItem.addActionListener(e -> {
                if (BookrPrototypeApp.getInstance() != null) {
                    if (target == 2) {
                        // Reset session on logout
                        BookrData.getInstance().setCurrentUser(null);
                        BookrData.getInstance().save();
                    }
                    BookrPrototypeApp.getInstance().selectScreen(target);
                }
            });
            menu.add(menuItem);
        }

        menu.show(invoker, x, y);
    }

    public static JPanel createShell(String screenTitle, String activeTab, JPanel content) {
        JPanel shellPanel = new JPanel(new BorderLayout());
        shellPanel.setBackground(COLOR_BG);

        // 1. Top Bar
        JPanel topBar = new JPanel(new GridBagLayout());
        topBar.setBackground(Color.WHITE);
        topBar.setBorder(BorderFactory.createMatteBorder(0, 0, 1, 0, COLOR_BORDER));
        topBar.setPreferredSize(new Dimension(1290, 64));

        GridBagConstraints gbc = new GridBagConstraints();
        gbc.insets = new Insets(0, 24, 0, 24);
        gbc.gridy = 0;

        // Brand Row containing scaled logo and text label
        gbc.gridx = 0;
        gbc.anchor = GridBagConstraints.WEST;
        JPanel brandPanel = new JPanel(new FlowLayout(FlowLayout.LEFT, 8, 0));
        brandPanel.setBackground(Color.WHITE);
        
        ImageIcon logoIcon = getLogo(26, 26);
        if (logoIcon != null) {
            brandPanel.add(new JLabel(logoIcon));
        }
        JLabel brandText = label("Bookr", FONT_SECTION_TITLE, COLOR_TEXT);
        brandPanel.add(brandText);
        topBar.add(brandPanel, gbc);

        // Separator and Title
        gbc.gridx = 1;
        gbc.insets = new Insets(0, 0, 0, 24);
        JLabel title = label("  |  " + screenTitle, FONT_SCREEN_TITLE, COLOR_TEXT);
        topBar.add(title, gbc);

        // Spacer to push search field to the right
        gbc.gridx = 2;
        gbc.weightx = 1.0;
        topBar.add(Box.createGlue(), gbc);
        gbc.weightx = 0.0;

        // Search Field
        gbc.gridx = 3;
        gbc.insets = new Insets(0, 0, 0, 24);
        JTextField search = placeholderField("Search textbooks, topics, notes...");
        search.setPreferredSize(new Dimension(300, 38));
        topBar.add(search, gbc);

        // User profile / Avatar
        gbc.gridx = 4;
        gbc.insets = new Insets(0, 0, 0, 10);
        JPanel avatar = new JPanel() {
            @Override
            protected void paintComponent(Graphics g) {
                super.paintComponent(g);
                Graphics2D g2 = (Graphics2D) g.create();
                g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
                g2.setColor(new Color(219, 238, 254));
                g2.fillOval(0, 0, getWidth() - 1, getHeight() - 1);
                g2.dispose();
            }
        };
        avatar.setPreferredSize(new Dimension(32, 32));
        avatar.setOpaque(false);
        avatar.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        topBar.add(avatar, gbc);

        // User Name label
        gbc.gridx = 5;
        gbc.insets = new Insets(0, 0, 0, 24);
        var curUser = BookrData.getInstance().getCurrentUser();
        String dispName = curUser != null ? curUser.username : "student";
        JLabel userName = label(dispName, FONT_BODY_BOLD, COLOR_TEXT);
        userName.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));
        userName.addAncestorListener(new javax.swing.event.AncestorListener() {
            @Override
            public void ancestorAdded(javax.swing.event.AncestorEvent event) {
                var u = BookrData.getInstance().getCurrentUser();
                userName.setText(u != null ? u.username : "student");
            }
            @Override
            public void ancestorRemoved(javax.swing.event.AncestorEvent event) {}
            @Override
            public void ancestorMoved(javax.swing.event.AncestorEvent event) {}
        });
        topBar.add(userName, gbc);

        // Add mouse listener to avatar and username to show popup dropdown menu
        MouseAdapter dropdownAdapter = new MouseAdapter() {
            @Override
            public void mouseClicked(MouseEvent e) {
                showProfileMenu(e.getComponent(), 0, e.getComponent().getHeight());
            }
        };
        avatar.addMouseListener(dropdownAdapter);
        userName.addMouseListener(dropdownAdapter);

        shellPanel.add(topBar, BorderLayout.NORTH);

        // 2. Sidebar
        JPanel sidebar = new JPanel();
        sidebar.setBackground(Color.WHITE);
        sidebar.setBorder(BorderFactory.createMatteBorder(0, 0, 0, 1, COLOR_BORDER));
        sidebar.setPreferredSize(new Dimension(200, 800));
        sidebar.setLayout(new BoxLayout(sidebar, BoxLayout.Y_AXIS));
        sidebar.add(Box.createVerticalStrut(22));

        String[] navItems = {"Dashboard", "Library", "Upload Textbook", "Recent Books", "Notifications", "Settings"};
        int[] screenTargets = {6, 27, 7, 28, 24, 25};

        for (int i = 0; i < navItems.length; i++) {
            String item = navItems[i];
            int target = screenTargets[i];
            boolean isActive = item.equals(activeTab);

            JPanel navBtn = new JPanel(new FlowLayout(FlowLayout.LEFT, 15, 10));
            navBtn.setMaximumSize(new Dimension(180, 42));
            navBtn.setCursor(Cursor.getPredefinedCursor(Cursor.HAND_CURSOR));

            JLabel btnLabel;
            if (isActive) {
                navBtn.setBackground(new Color(232, 241, 255));
                btnLabel = label(item, FONT_BODY_BOLD, COLOR_PRIMARY);
            } else {
                navBtn.setBackground(Color.WHITE);
                btnLabel = label(item, FONT_BODY, COLOR_TEXT);
            }
            navBtn.add(btnLabel);

            navBtn.addMouseListener(new MouseAdapter() {
                @Override
                public void mouseClicked(MouseEvent e) {
                    if (BookrPrototypeApp.getInstance() != null) {
                        BookrPrototypeApp.getInstance().selectScreen(target);
                    }
                }
                @Override
                public void mouseEntered(MouseEvent e) {
                    if (!isActive) {
                        navBtn.setBackground(new Color(248, 250, 252));
                    }
                }
                @Override
                public void mouseExited(MouseEvent e) {
                    if (!isActive) {
                        navBtn.setBackground(Color.WHITE);
                    }
                }
            });

            sidebar.add(navBtn);
            sidebar.add(Box.createVerticalStrut(8));
        }

        sidebar.add(Box.createVerticalGlue());
        JLabel versionInfo = label("Bookr Prototype", FONT_SMALL, COLOR_MUTED);
        versionInfo.setBorder(BorderFactory.createEmptyBorder(0, 20, 20, 0));
        sidebar.add(versionInfo);

        shellPanel.add(sidebar, BorderLayout.WEST);

        // 3. Center Content
        shellPanel.add(content, BorderLayout.CENTER);

        // 4. Footer
        JPanel footerPanel = new JPanel(new FlowLayout(FlowLayout.LEFT, 24, 8));
        footerPanel.setBackground(Color.WHITE);
        footerPanel.setBorder(BorderFactory.createMatteBorder(1, 0, 0, 0, COLOR_BORDER));
        footerPanel.add(label("Ready | Local workspace | AI responses grounded in selected textbook context", FONT_SMALL, COLOR_MUTED));
        shellPanel.add(footerPanel, BorderLayout.SOUTH);

        return shellPanel;
    }

    // Custom text field with placeholder capability
    private static class JPlaceholderTextField extends JTextField {
        private final String placeholder;

        public JPlaceholderTextField(String placeholder) {
            this.placeholder = placeholder;
            addFocusListener(new FocusListener() {
                @Override
                public void focusGained(FocusEvent e) {
                    repaint();
                }

                @Override
                public void focusLost(FocusEvent e) {
                    repaint();
                }
            });
        }

        @Override
        protected void paintComponent(Graphics g) {
            super.paintComponent(g);
            if (getText().isEmpty() && placeholder != null && !isFocusOwner()) {
                Graphics2D g2 = (Graphics2D) g.create();
                g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
                g2.setColor(COLOR_MUTED);
                g2.setFont(getFont());
                FontMetrics fm = g2.getFontMetrics();
                Insets insets = getInsets();
                int x = insets.left;
                int y = (getHeight() - fm.getHeight()) / 2 + fm.getAscent();
                g2.drawString(placeholder, x, y);
                g2.dispose();
            }
        }
    }

    // Custom password field with placeholder capability
    private static class JPlaceholderPasswordField extends JPasswordField {
        private final String placeholder;

        public JPlaceholderPasswordField(String placeholder) {
            this.placeholder = placeholder;
            addFocusListener(new FocusListener() {
                @Override
                public void focusGained(FocusEvent e) {
                    repaint();
                }

                @Override
                public void focusLost(FocusEvent e) {
                    repaint();
                }
            });
        }

        @Override
        protected void paintComponent(Graphics g) {
            super.paintComponent(g);
            if (getPassword().length == 0 && placeholder != null && !isFocusOwner()) {
                Graphics2D g2 = (Graphics2D) g.create();
                g2.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
                g2.setColor(COLOR_MUTED);
                g2.setFont(getFont());
                FontMetrics fm = g2.getFontMetrics();
                Insets insets = getInsets();
                int x = insets.left;
                int y = (getHeight() - fm.getHeight()) / 2 + fm.getAscent();
                g2.drawString(placeholder, x, y);
                g2.dispose();
            }
        }
    }
}
