# SoulChat Next — Product and Engineering Blueprint

## Mission
An opt-in emotional wellness companion that uses five days of voluntary mood check-ins to recommend supportive activities and safe social connections. This is not a clinical diagnostic tool.

## Five-day onboarding
- Day 1: consent, interests, social preferences, baseline check-in.
- Days 2–4: optional mood (self-report), journal, energy, sleep, activity and goals.
- Day 5: user-controlled summary with uncertainty, suggested activities, and explanation of recommendations.
- Fewer than five check-ins: offer generic recommendations; never invent a personality classification.
- Allow skipping any field, pausing, exporting or deleting data.

## Core features
1. Private chat with AI, streaming responses and transparent AI disclosure.
2. Daily mood tracker and journaling; mood timeline and editable insights.
3. Personalized suggestions with reasons, user feedback and opt-out.
4. Interest-based groups and connections, based on explicit preferences and consent, not inferred sensitive traits.
5. Friend requests, blocking, reporting, moderation, privacy controls.
6. Optional community feed and group events; no automatic posting or unsolicited contact.
7. Safety flows for distress, with local emergency resources; no diagnosis or treatment claims.
8. Accessibility, multilingual UI, notifications by opt-in, and account deletion.

## Proposed architecture (validate against existing code before implementation)
- Web: Next.js + TypeScript, accessible component library.
- API: FastAPI or NestJS; typed endpoints, OpenAPI contracts.
- Database: PostgreSQL with row-level authorization and migrations.
- Queue/cache: Redis; background jobs for summaries and notifications.
- AI provider abstraction: configurable LLM API, streaming, rate limits, moderation, structured outputs and provider fallback.
- Matching: deterministic rules from user-selected interests/preferences first; AI can explain but must not decide access or assign fixed psychological labels.
- Auth: managed OAuth/passkeys, short-lived sessions, secure cookies, CSRF protection.
- Observability: privacy-preserving logs, metrics, error reporting and audit trails.

## Suggested data entities
users, consents, mood_checkins, journals, interests, recommendations, recommendation_feedback, groups, memberships, friend_requests, blocks, reports, moderation_actions, deletion_requests.

## Security and privacy requirements
- Explicit consent before collecting mood/journal data or suggesting matches.
- Treat mood/journal information as sensitive. Minimize collection and retention.
- Encrypt in transit and at rest, restrict access by user, protect secrets server-side.
- Do not transmit private journal text to social networks or other users.
- Use privacy-by-default profiles, no public mood scores or psychological labels.
- Set retention periods and document provider data handling before launch.
- Test for prompt injection, abuse, harmful advice, data leakage, and unauthorized access.
- Review applicable Indian data protection requirements and platform age rules before launch.

## Delivery phases
1. Audit current repository, identify runnable app and existing dependencies.
2. Build auth, consent, check-ins, secure storage and tests.
3. Add AI chat, five-day summary and explainable activity recommendations.
4. Add opt-in communities, matching, moderation and reporting.
5. Run accessibility, security, privacy and load tests; deploy staging before production.

## Acceptance criteria
- Five-day insights only use explicitly provided check-ins.
- User can revoke consent, export and delete personal data.
- No recommendation reveals private check-in content to another user.
- Blocking prevents future interactions.
- Moderation and safety fallbacks work even if AI API is unavailable.
- CI runs lint, types, tests and dependency scanning.

## Current repository assessment
At time of drafting, README.md contains only 'Soulchat'. No package.json or root requirements.txt was found. The application stack and source tree still need to be inspected; this blueprint is a plan, not a claim of implemented features.
