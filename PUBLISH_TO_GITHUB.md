# Publish this prepared checkout to GitHub

This folder is already a Git repository with a `main` branch and an initial commit.

1. Open <https://github.com/new> while signed in as `kushagrastudio`.
2. Create a repository named **DeepTutor-Student-Edition**. Choose Public or Private as you prefer.
3. Leave **Add a README**, **Add .gitignore**, and **Choose a license** unchecked. This checkout already contains those files and its Git history.
4. Open a terminal in this folder and run:

```bash
git remote add origin https://github.com/kushagrastudio/DeepTutor-Student-Edition.git
git push -u origin main
```

If you chose a different repository name, replace the URL with that repository's HTTPS URL.

The push sends the complete source tree and the prepared commit. It does not publish a built desktop installer or hosted website; those require separate build and deployment steps.
