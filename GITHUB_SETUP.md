# GitHub Publication and Collaboration Setup

These are manual instructions. This project will not create or publish a repository
or invite collaborators automatically.

## 1. Create a repository

1. Sign in to GitHub.
2. Choose **New repository**.
3. Enter a repository name such as `statsteps`.
4. Add no README, license, or `.gitignore` if you want this local project to remain
   the source of truth.
5. Choose **Private** for restricted review or **Public** for open publication.
6. Create the repository.

## 2. Invite a collaborator

For a private repository:

1. Open **Settings > Collaborators**.
2. Choose **Add people**.
3. Enter `suntez` and send the invitation.
4. In the same collaboration interface, assign the **Developer** role if that role
   is available for the repository/organization plan.
5. Do not change repository or account settings until the collaborator accepts.

For an organization repository, add `suntez` through **Teams or outside
collaborators** and assign a team or role with Developer permissions.

## 3. Clone and configure

```powershell
git clone <repository-url>
cd <repository-name>
git config user.name "Your Name"
git config user.email "Your Email"
```

## 4. Use a feature branch

```powershell
git switch -c feature/initial-statsteps
git add .
git commit -m "Add StatSteps package and report"
git push -u origin feature/initial-statsteps
```

Open a Pull Request from the feature branch into `main`. Review the diff before
merging.

## 5. Avoid conflicts and secrets

- Pull `main` frequently and rebase or merge feature branches before submission.
- Keep one logical change per commit.
- Never commit API keys, passwords, access tokens, private reports, or personal
  datasets.
- Use `.env` files only locally and add sensitive names to `.gitignore`.
- Revoke any credential that is accidentally committed and rotate it immediately.
