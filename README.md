# Stay Online Always

Keep your presence active 24/7 across platforms using scheduled GitHub Actions.

## Supported Platforms

- **Slack** — Sets user presence to active via [`users.setPresence`](https://docs.slack.dev/reference/methods/users.setPresence/)

## Setup

### Slack

1. Create a Slack app at https://api.slack.com/apps
2. Add the `users:write` OAuth scope under **User Token Scopes** (not Bot Token Scopes)
3. Install the app to your workspace
4. Copy the **User OAuth Token** (`xoxp-...`)
5. In your GitHub repo, go to **Settings > Secrets and variables > Actions**
6. Add a secret named `SLACK_USER_TOKEN` with the token value

The workflow runs every 5 minutes and can also be triggered manually from the Actions tab.


## Development Guidelines

1. This repository is developed with AI-first approach. Future contributions should also take advantage of AI-first approach as we don't expect this repository to be ultra-complex!
2. We welcome Open Source Contributions for different work platforms integrations to keep our users staying online 24/7. Please submit a pull requests and tag me @jennwah for reviews approvals. The review process usually takes only minutes and I don't expect long running code reviews.
3. Feel free to recommend to your buddies as well. Let them be free at work and not get micromanaged by insecured managers! <3