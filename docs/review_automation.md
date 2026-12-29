# Project HS review automation

Push a versioned prompt or review request to claude/project-thread-kh2kzb. Under Actions → HS prompt handoff open the run summary. Manual Run workflow is also supported. The highest numeric prompt version wins. A newer run cancels an older run. The default check lists missing section tags and the matching request. This is not a content review.

## Optional AI round

Only enable after authorizing provider data sharing and billing. Under Settings → Secrets and variables → Actions, add repository secrets OPENAI_API_KEY and ANTHROPIC_API_KEY. Set repository variable HS_CLAUDE_MODEL to an available Anthropic model ID. Set HS_AI to enabled last. Delete HS_AI to disable. Restrict pushes and protect workflow and script changes before providing secrets. Keep credentials and confidential material out of the documents.

Each enabled run sends the latest prompt, matching request if present, and docs/prototype_review.md to OpenAI and Anthropic. The first OpenAI review goes to Claude and both opinions go back to OpenAI for reconciliation. Three API requests maximum per run, billed separately from chat subscriptions. Results appear in the run summary for repository readers. These API sessions have no access to existing chats. The job has read-only repository permissions and cannot change files, approve a build, or submit to 3D Builds.
