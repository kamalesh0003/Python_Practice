# Upload this project to GitHub and copy the link

The evaluation sheet asks you to paste a GitHub link.

## Option A — GitHub website (easiest)

1. Open [https://github.com/new](https://github.com/new).
2. Repository name: `EmployeeOnboardingProcessor` (or `DAY6-EmployeeOnboardingProcessor`).
3. Keep it **Public** unless your instructor said Private.
4. Do **not** add a README, `.gitignore` or licence (this folder already has them).
5. Click **Create repository**.
6. On the next page, choose **uploading an existing file**.
7. Drag the entire contents of `EmployeeOnboardingProcessor` into the browser
   (or zip it, but unzipped files are clearer for the evaluator).
8. Commit the files.
9. Copy the URL from the address bar, for example:

   ```text
   https://github.com/<your-username>/EmployeeOnboardingProcessor
   ```

10. Paste that URL into the Excel sheet.

## Option B — Git command line

In a terminal, from this folder:

```bash
cd DAY6/EmployeeOnboardingProcessor
git init
git add .
git commit -m "DAY6: Automated Employee Onboarding Document Processor"
git branch -M main
git remote add origin https://github.com/<your-username>/EmployeeOnboardingProcessor.git
git push -u origin main
```

Then copy `https://github.com/<your-username>/EmployeeOnboardingProcessor`.

## What the evaluator should see

After opening the link they should find `app.py`, `demo1.py`, `demo2.py`,
`test_app.py`, `requirements.txt`, `supporting_files/` and this README.
