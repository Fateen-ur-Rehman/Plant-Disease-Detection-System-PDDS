# Publishing checklist

1. Extract the ZIP into a fresh folder. Do not merge it into the old 5–7 GB folder.
2. Run the README setup and tests. Review the code and confirm all project contributors authorize public release. Confirm your institution allows it if this was coursework.
3. If all rights holders approve MIT for original code, replace the placeholder in LICENSE-MIT-DRAFT.txt with their names, rename to LICENSE, and update the README license paragraph accordingly. Do not push the draft as a license.
4. Model weights are intentionally ignored by Git. The same applies to sample photos. After documenting permission, run `python prepare_public_assets.py models samples --rights-reviewed` for the approved groups only. See ASSET_RIGHTS.md. Otherwise keep them local; public users can train from a permitted dataset.
5. Create an empty public GitHub repository named PlantGuard-PDDS (no README, license or .gitignore through GitHub).
6. Run these commands in VS Code PowerShell from the extracted PlantGuard-PDDS folder. Replace YOUR_USERNAME with your real GitHub username.

```powershell
git init -b main
git add .
git status --short
git diff --cached --stat
git ls-files
git commit -m "Initial PlantGuard PDDS open-source release"
git remote add origin https://github.com/YOUR_USERNAME/PlantGuard-PDDS.git
git push -u origin main
```

Review staged names before committing: no .env, dataset, private PDF, caches, or unauthorized sample or model files. If Git asks for identity, use `git config user.name "YOUR NAME"` and `git config user.email "YOUR EMAIL"`, then retry the commit. Sign in in the Git credential prompt if asked. Open the repository page and check visibility, README, license, tests and Actions. No LFS is required for this preparation ZIP.
