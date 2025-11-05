```markdown
# Syllabus Sage: Course Policy Chatbot

## Overview

Syllabus Sage is a domain-specific chatbot designed to answer student questions about university course syllabi. Its primary goal is to provide instant answers to common student inquiries, thereby significantly reducing the email load on professors and improving student access to critical course information. By leveraging natural language processing and a knowledge base built from course syllabi, Syllabus Sage offers a convenient and efficient way for students to find answers to their questions about course policies, grading schemes, assignments, and other important details.

## How to Run

To run Syllabus Sage, follow these steps:

1.  **Install Dependencies:** Ensure you have Python installed (preferably Python 3.7 or higher). Navigate to the project directory in your terminal and run the following command to install the necessary dependencies:

    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Chatbot:** After installing the dependencies, execute the `main.py` file using the following command:

    ```bash
    python main.py
    ```

    This will start the chatbot application.

## Example Output

Once running, the chatbot will typically present a prompt in the console, inviting the user to ask a question.  The output will vary depending on the specific question asked and the content of the syllabi it has been trained on. Here's an example of a potential interaction:

**User:** What is the late submission policy?

**Chatbot:** Late submissions will be penalized 10% per day.  Submissions more than 3 days late will not be accepted. Please contact the professor in advance if you anticipate needing an extension.

The chatbot is designed to extract relevant information from the syllabus and provide concise and accurate answers to user queries.  The accuracy and completeness of the answers depend on the quality and comprehensiveness of the syllabus data used to train the chatbot.
```