# ToErr: An AI Powered Error Translation CLI tool 
    #### Video Demo:  <URL HERE>
    #### Description:

    What is ToErr?

        ToErr is an AI-powered CLI tool that intercepts cryptic error messages from the terminal and translates them into beginner-friendly, actionable advice.

        It is common for students and developers to encounter a wide range of errors, from simple syntax mistakes to complex memory issues like segmentation faults. While veteran programmers recognize these instantly, beginners often waste time manually copying errors into search engines or LLMs. ToErr eliminates this friction by providing an immediate, high-quality explanation and a suggested fix directly within the terminal.

    ### How to Use
        1. **Set up API Key**: Add `GEMINI_API_KEY` to a `.env` file.
        2. **Install dependencies**: `pip install -r requirements.txt`
        3. **Execute**: `python project.py <your_command>`

        For Example:

            Check Python Program: python project.py python your_script.py

            Check C Program: python project.py gcc your_program.c

        View the Analysis: If your program succeeds, you will see the normal output. If it crashes, ToErr will automatically display a color-coded panel explaining the error.


    How ToErr works:

        To Err essentially does 4 things:
        1. Reads the CLI text
        2. Sends it to GEMINI using GEMINI API
        3. GEMINI translates the cryptic error messages and sends it back to the terminal
        4. ToErr displays the final message in a prettier more readable format

    Code Structure of ToErr:

        ToErr is built using an Object-Oriented Programming (OOP) approach, dividing the labor between three specialized classes that work in a pipeline.

        1. The Execution Phase (CommandRunner Class)
        The process starts here. Instead of the user running their code directly, the CommandRunner acts as a "middleman."

        Mechanism: It uses Python's subprocess module to create a hidden background terminal.

        The "Catch": It executes the user's command (like gcc or python) and listens specifically for the Standard Error (stderr) stream.

        Outcome: If the program crashes, the CommandRunner captures that raw, messy error text and stores it in an object variable for the next phase.

        2. The Analysis Phase (AIAnalyzer Class)
        Once we have the raw error, the "Brain" of the project takes over.

        The Connection: This class securely initializes a connection to the Gemini 2.5 Flash model using the google-genai SDK.

        Structured Output: Unlike a normal chatbot, this class uses a Pydantic Model (ErrorExplanation) to force Gemini to return data in a strict JSON format.

        The Logic: It sends the raw error along with a "System Instruction" that tells the AI to act as a CS mentor. The AI identifies the Primary Domino (root cause) and explains the underlying concept.

        3. The Formatting Phase (TerminalFormatter Class)
        The final step is turning raw data into a user-friendly interface.

        The "Voice": Raw JSON is hard to read. This class uses the Rich library to parse the AI's response.

        The UI: It creates a color-coded Panel with a red border. It uses Markdown to style the text, making the "Location" and "Suggested Fix" stand out clearly.

        Cascading Logic: It is designed to loop through multiple errors, ensuring that even if a C compiler throws a dozen issues, each one gets its own formatted explanation.

    Why Gemini 2.5 Flash? Optimized for speed and low latency, ensuring the student doesn't wait long for an explanation.

    Why Pydantic? To ensure Type Safety. If the AI returns a messy response, Pydantic catches it before it breaks the UI.

    Why Subprocess? To remain "language agnostic." ToErr doesn't care if you're running Python, C, Java, or Rust—as long as it prints to the terminal, ToErr can read it.



