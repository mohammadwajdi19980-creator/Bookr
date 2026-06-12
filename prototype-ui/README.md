# Bookr Desktop Application

Bookr is an interactive, AI-powered textbook study assistant. It helps students study smarter by transforming static PDF textbooks into an active learning workspace.

## Key Features

- **Local Authentication & Security**: Register and log in securely on your local device. Includes support for password recovery utilizing user-defined security questions.
- **Session Persistence ("Remember Me")**: Keep your study session active across application launches.
- **Lightweight Database**: Uses a local JSON-based storage engine to save textbook progress, outline states, user profiles, notifications, and generated quiz records.
- **Microservices-driven PDF Extraction**: Integrates with a background PDF extraction service (written in Python/Flask with `pypdf`, featuring a local Java HTTP server as a robust fallback) to parse textbook structures, page counts, and outlines.
- **Interactive Reader & Text Selection**: Navigate books via dynamic chapter tree tables. Selected text is rendered in high-contrast (white text on black selection background) and persists when focus is shifted, ensuring maximum readability.
- **Generative AI Integration**: Connected to Google Gemini, OpenAI GPT, and Anthropic Claude APIs to support advanced interactive features:
  - **AI Explain**: Explains selected text segments in context.
  - **AI Ask Chat**: A free-form conversational chat scoped to the active textbook chapter.
  - **AI Summarize**: Generates structured summaries and revision checklists.
  - **Quiz Generator**: Formulates multiple-choice quizzes from your study material, complete with automated grading and detailed explanations.
  - **Visual Flowcharts**: Automatically renders vector-based conceptual flowcharts for topics.
- **Centralized Settings**: Manage API keys, preferred AI models, custom endpoints, workspaces, and import configuration files (`.env` or `.json`) dynamically.

## Project Structure

- `prototype-ui/`: Core Java Swing application (Maven project).
  - Main class: `com.bookr.prototype.BookrPrototypeApp`
- `processing-service/`: Python Flask microservice (`app.py`) for PDF outline extraction.

## Getting Started

### Prerequisites

- Java Development Kit (JDK) 17 or higher
- Maven 3.x
- Python 3.x (optional, for PDF outline processing microservice)

### Building and Running

1. **Clean compile and package** the Maven project:
   ```bash
   mvn clean package
   ```
2. **Execute the desktop application**:
   ```bash
   mvn compile exec:java -Dexec.mainClass="com.bookr.prototype.BookrPrototypeApp"
   ```

Upon launch, the application will automatically attempt to spin up the Python microservice. If Python or `pypdf` is not available, it will gracefully fall back to the embedded Java HTTP processing server running on port 5050.
