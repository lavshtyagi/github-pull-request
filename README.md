# Pull request merge predictor

Paste a link to a GitHub pull request and see how likely it is to be merged, and why.

**Status: planning. There is no working code yet.**

## The idea

1. **Collect** past pull requests from public projects.
2. **Train** a model on the older ones and test it on the newer ones.
3. **Predict** the chance that a new pull request will be merged.
4. **Explain** the result using similar past pull requests and what the maintainers said.
5. **Keep score** in public, including the wrong predictions.

## Layout

| Folder             | What goes in it                                                    |
| ------------------ | ------------------------------------------------------------------ |
| `collector/`       | Downloads pull requests from GitHub                                |
| `notebooks/`       | Exploring the data                                                 |
| `ml/`              | Turning pull requests into numbers, training and testing the model |
| `backend/`         | The API                                                            |
| `agent/`           | Finds similar pull requests and writes the explanation             |
| `frontend/`        | The web page                                                       |
| `tests/`           | Automatic tests                                                    |
| `data/`, `models/` | Collected data and trained models (not uploaded)                   |

## Steps

**Proof of concept, on a laptop**

- [x] 0. Set up Python and the tools
- [ ] 1. Pull one pull request from a link
- [ ] 2. Collect many pull requests
- [ ] 3. Explore the data
- [ ] 4. Turn pull requests into numbers
- [ ] 5. Split the data and set a score to beat
- [ ] 6. Build the first model
- [ ] 7. Try better models
- [ ] 8. Predict a live pull request
- [ ] 9. Build the API
- [ ] 10. Explain the prediction
- [ ] 11. Build the page

**Production, with a public link**

- [ ] 12. Deploy
- [ ] 13. Collect data daily and launch the scoreboard
- [ ] 14. Add limits, tests and logs

I am building this to learn machine learning from the basics, with Claude as a tutor and reviewer.
