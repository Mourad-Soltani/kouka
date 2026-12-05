# Security — credentials, scopes, rotation

## Credential model

Kouka uses two credential classes:

1. **GitHub personal access tokens (PATs)** for repository access (public `kouka`, private `kouka-private`).
2. **Provider API keys** (OpenAI, Anthropic, etc.) for baseline and sealed-run inference only under documented retention terms (ZDR when available; E6 fallback otherwise).

No long-lived secrets are committed to either repository. Secrets live in the operator environment or a sealed secret store, never in git history, issues, or PROGRESS logs.

## Scopes

| Resource | Minimum scope | Notes |
| --- | --- | --- |
| `kouka` (public) | `contents: write`, `issues: write`, `pull_requests: write` | Harness, docs, scorecard |
| `kouka-private` | `contents: write` | Corpus, gold, prompts, seals, finetune |
| Provider APIs | inference only | Prefer zero-data-retention endpoints |

Fine-grained PATs are preferred over classic tokens. Do not grant `delete_repo`, org admin, or unrelated repo access.

## Rotation

- Rotate GitHub PATs at least every 90 days, or immediately after any paste into chat, logs, CI output, or a ticket.
- Treat any token that has appeared in a conversation or screenshot as **compromised**: revoke it in GitHub → Settings → Developer settings → Personal access tokens, then issue a replacement.
- Provider keys: rotate on the same cadence; revoke on suspicion of exposure.

## Revoke procedure

1. Revoke the token/key at the issuer (GitHub or provider console).
2. Confirm automated jobs fail closed (no silent fallback to an old secret).
3. Issue a new credential with the minimum scopes above.
4. Update only the operator environment / secret store — never commit the new value.
5. Record the rotation date in the private ops log (kouka-private), not in the public repo.

## Denylist and private data

Private paths (`private_gold`, `calibration`, `regression`, `corpus`, `prompts`, `config`, `finetune`, `seals`) must never appear in the public repo. Pre-commit and CI denylist enforce this. Engineer validation of gold items is by ID and rule codes only.

## Reporting

Suspected credential exposure or private-data leakage: revoke first, then record in kouka-private and notify the founder.
