# ============================================================================
# main.py - Entry point for our ReAct LangGraph agent project
# ============================================================================
# Currently just a sanity check, but now also loads environment variables
# from the .env file so API keys are available when we add real logic later.


# Import the helper that reads .env files and injects their contents
# into the process's environment variables. After calling it, any
# subsequent code (or library we use, like ChatOpenAI) can read keys
# like OPENAI_API_KEY from os.environ as if they were set system-wide.
from dotenv import load_dotenv


# Actually load the .env file now. By default, load_dotenv looks for a
# file named ".env" in the current working directory (or walks up the
# folder tree until it finds one).
#
# WHY override=True:
# The default behavior is to NOT overwrite environment variables that
# already exist at the system level. On Windows, stale values often
# persist in the system environment (e.g., an old OPENAI_API_KEY set
# months ago in System Properties). Those would silently win over the
# fresh values in .env, causing confusing auth errors that look like
# your .env isn't working.
#
# Setting override=True forces values from .env to take precedence,
# which is what we almost always want during development.
# (The instructor's video uses plain load_dotenv() without override,
# which works fine on his Mac but can cause headaches on Windows.)
load_dotenv(override=True)


# Standard Python idiom: only run the block below when this file is
# executed directly (via `python main.py`), not when it's imported.
# See previous commit for full explanation of __name__ == "__main__".
if __name__ == "__main__":
    # Simple print to verify the file runs end-to-end.
    # At this point, calling os.getenv("OPENAI_API_KEY") would return
    # the value from our .env file — we're not using it yet, but it's
    # loaded and ready for the next lecture.
    print("Hello ReAct LangGraph with Function Calling")