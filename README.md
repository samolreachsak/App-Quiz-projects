# Quiz Application

A web version of our Python terminal quiz app. Final comp survey project.

## Features

- Sign in with your name, and sign out
- Choose a category, search categories or pick a random one
- Up to 10 random multiple-choice questions per quiz
- Instant feedback on each answer
- Final score, percentage and a message
- Quiz history for the signed-in name

## Built with

- HTML, CSS and JavaScript
- Python and SQLite for the original terminal app and question export

## Files

| File | Purpose |
|---|---|
| `index.html` | The web app |
| `questions.json` | Questions exported from the SQLite database |

## Run it locally

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run `py -m http.server 8000` (on macOS or Linux, use `python3`).
4. Open http://localhost:8000 in your browser.

Opening `index.html` by double-clicking it will not load the questions.

## Limitations

- Sign-in only asks for a name. It is not a secure account.
- History is saved in the browser, so it stays on that device.
- Correct answers can be seen in `questions.json`, so the app is for practice, not exams.
