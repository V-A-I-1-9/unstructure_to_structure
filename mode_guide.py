EXAMPLES = {
    "Organize notes": "Field visit:\n• Interview the librarian on Friday\n• Record how books are returned\n\nOpen questions:\nWho approves a lost-book request?",
    "Format Python": "def total(items):\n return sum( item['price']*item['quantity'] for item in items )\n",
    "Python outline": "from pathlib import Path\n\nclass Notebook:\n    def read(self, path):\n        return Path(path).read_text()\n",
    "Action plan": "Our team has ten days to demo a library search tool. Build a search screen, test with five queries, and prepare a two-minute walkthrough.",
    "Project blueprint": "Students lose reading lists across chats. We want a searchable shelf for one class. Start with pasted links and titles.",
    "Requirements checklist": "Submit the report by Friday. Include setup instructions, a screenshot of search, and three test cases. The cover page is already finished.",
    "AI summary": "Team sync: Maya finished the search screen. Import is still blocked on a sample file. Ravi will send one on Thursday. We haven't picked a launch date.",
}
HINTS = {
    "Organize notes": "Group lines under existing headings and keep the original wording.",
    "Format Python": "Clean up spacing, indentation and line breaks with Ruff. Your code is never executed.",
    "Python outline": "Find imports, classes and functions with source line numbers. Code is never executed.",
    "Action plan": "Turn a goal into steps, deliverables and a time estimate.",
    "Project blueprint": "Describe the problem, audience, features and first release.",
    "Requirements checklist": "Extract tasks and their completion status.",
    "AI summary": "Group key facts, decisions and open questions under headings.",
}


SAMPLE_OUTPUT = {
    "Organize notes": (
        "Field visit",
        "Interview the librarian on Friday · Record how books are returned",
    ),
    "Format Python": (
        "Formatted Python",
        'return sum(item["price"] * item["quantity"] for item in items)',
    ),
    "Python outline": ("Notebook.read", "Method inside Notebook · lines 4–5"),
    "Action plan": (
        "Prepare the walkthrough",
        "Test five search queries, then record a two-minute demo.",
    ),
    "Project blueprint": (
        "First release",
        "A searchable shelf of reading links for one class.",
    ),
    "Requirements checklist": (
        "Report submission",
        "Pending · Include setup instructions and three test cases.",
    ),
    "AI summary": (
        "Open questions",
        "The launch date is undecided. Import is waiting on a sample file.",
    ),
}
