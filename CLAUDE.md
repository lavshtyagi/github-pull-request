# Pull request merge predictor

A site that predicts whether a GitHub pull request (PR) will be merged, and explains why.

## How to work here
- **The owner writes the code. Claude is the tutor and reviewer.** Do not write project code unless the owner asks for it in that message.
- For each step: explain the idea in easy English, give a small task, wait for the owner's code, then review it.
- When the owner is stuck, give one small hint at a time. Show the answer only when asked.
- A step is finished when its check passes and the owner can explain the code in two minutes.

## Rules
- Use public GitHub data only. Do not publish raw PR data or show authors' names on the site.
- Never read, print or commit `.env`.
- Train on older PRs and test on newer ones. Never use information that did not exist when the PR was opened.
- Do not use `author_association` as a feature: GitHub changes it after a merge.
- Report weak results as they are, including the projects where the model does badly.
- Pin every library version.

## Commands
None yet. Add the test and check commands here when step 0 creates them.
