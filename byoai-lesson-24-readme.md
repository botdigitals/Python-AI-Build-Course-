# Build Your Own AI and Automations Using Python: Course Code

All the notebooks and files for the free course **Build Your Own AI and Automations Using Python** on [botdigitals.com](https://botdigitals.com). In Part A you build a small GPT-style language model from scratch. In Part B you use the Gemini API and normal Python tools to automate real tasks, and the course ends with a daily digest bot that runs by itself.

This is a teaching project. The model is tiny and is **not** ChatGPT. See the limits below.

## How to open a notebook

Tap **Open** in the table. The notebook opens in Google Colab, in your browser, with nothing to install. Run the cells from top to bottom. Notebooks that call Gemini need your own key in Colab Secrets (Lesson 16 shows how). No key is stored in this repository.

## Lessons

| # | Lesson | Notebook |
|---|---|---|
| 1 | What Is an LLM and What Will We Build? | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_1.ipynb) |
| 2 | Set Up Google Colab and Run Your First Code | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_2.ipynb) |
| 3 | Python Basics I: Variables, Text, Numbers and Loops | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_3.ipynb) |
| 4 | Python Basics II: Functions, Lists, Dictionaries and Files | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_4.ipynb) |
| 5 | The Math You Need: Tensors, Probability and Gradients | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_5.ipynb) |
| 6 | Build a Tokenizer from Scratch | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_6.ipynb) |
| 7 | The Smallest Language Model: A Bigram Model | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_7.ipynb) |
| 8 | The Training Loop: Loss, Optimizer and Overfitting | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_8.ipynb) |
| 9 | Attention: Letting the Model Look Back | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_9.ipynb) |
| 10 | The Transformer Block | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_10.ipynb) |
| 11 | Choose and Clean Your Training Data | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_11.ipynb) |
| 12 | Train Your First Real Model | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_12.ipynb) |
| 13 | Generate Text: Temperature, Top-k and Sampling | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_13.ipynb) |
| 14 | Evaluate Your Model and Understand Its Limits | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_14.ipynb) |
| 15 | Save, Reload and Demo Your Model | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_15.ipynb) |
| 16 | APIs, JSON and Your First Gemini Call | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_16.ipynb) |
| 17 | Prompts and Structured Output | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_17.ipynb) |
| 18 | Automate Files and PDFs with AI | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_18.ipynb) |
| 19 | Google Sheets and Email Automation | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_19.ipynb) |
| 20 | Schedule Your Automation with GitHub Actions | [Files](lesson_20/) (no notebook, runs on GitHub Actions) |
| 21 | Build an AI Chatbot with Gradio | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_21.ipynb) |
| 22 | Function Calling: A Mini AI Agent | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_22.ipynb) |
| 23 | Capstone: The Daily Digest Bot | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_23.ipynb) |
| 24 | Show Your Work and What to Learn Next | [Open](https://colab.research.google.com/github/botdigitals/Python-AI-Build-Course-/blob/main/Lesson_24.ipynb) |

## Demo

The Lesson 23 digest bot sends this email to its owner and saves the same notes in a Google Sheet.

![The daily digest email](docs/digest-email.png)

![The digest tab in Google Sheets](docs/digest-sheet.png)

## Other folders

| Folder | What is in it |
|---|---|
| [model/](model/) | the tiny GPT from Part A (weights, code, [model card](model/MODEL_CARD.md)) |
| [data/](data/) | `lesson18_results.json`, the sample summaries used in Lesson 19 |
| [lesson_20/](lesson_20/) | the heartbeat script and workflow from Lesson 20 |
| [lesson_23/](lesson_23/) | `digest.py` and `digest.yml`, the daily digest bot from Lesson 23 |

## Safety

- No API key, service account key, app password or Sheet ID is kept in any file here. Keys live in Colab Secrets and GitHub Secrets.
- The Lesson 24 notebook scans this repository, including its history, for key-like text. Run it again before you share the link.
- All data used in the lessons is public or made up.

## Limits

- The model has 118,353 parameters, sees 128 characters at a time and was trained on three old books. It writes text in their style and often makes mistakes.
- Gemini free-tier limits, model names and prices change. The notebooks were run on Google Colab in November and December 2026, and they may need small changes later.
- A scheduled GitHub Actions run can start hours late.
