# Security — credentials, scopes, rotation

## Credential model

Kouka uses two credential classes:

1. **GitHub personal access tokens (PATs)** for repository access (public `kouka`, private `kouka-private`).
2. **Provider API keys** (OpenAI, Anthropic, etc.) for baseline and sealed-run inference only under documented retention terms (ZDR when available; E6 fallback otherwise).
3. **Deploy keys** (read-only preferred) for private-repo clone/CI only.

No long-lived secrets are committed to either repository. Secrets live in the operator environment or a sealed secret store, never in git history, issues, or PROGRESS logs.

## Credential state (binding as of 2026-12-06)

| Credential | State | Detail |
| --- | --- | --- |
| PAT used 2026-12-06 (agent runs) | **COMPROMISED — REVOKE** | Pasted into chat / agent context. Founder must revoke immediately in GitHub → Settings → Developer settings → Personal access tokens. Do not reuse. |
| Replacement for private access | **Deploy key (planned)** | Read-only deploy key for `kouka-private` only. Fingerprint (SHA256): `SHA256:2kejcbXYFozc7ez66bZs8SHw/zDknI//Xkwg6m4dnlM`. Algorithm: ed25519. Comment: `kouka-private-deploy-read-only@2026-12-06`. |
| Deploy key scope | **kouka-private, read-only** | No write. No access to public `kouka` via this key. |
| Deploy key rotation | **+90d → 2026-03-06** | Rotate or re-issue by that date, or sooner on suspicion. |
| Private-repo writes | **Founder only** | Engineer/agent does not hold write credentials to `kouka-private`. Founder owns all private-repo writes (corpus, gold, prompts, seals, finetune). |

### Deploy key install / revoke procedure (founder)
1. **Install:** GitHub → `kouka-private` → Settings → Deploy keys → Add deploy key. Paste the public key (`ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICDWFRRW8CTPAYvkwjhrzsAsTmYz5MTkIyWaoWne7fu6`). Leave “Allow write access” **unchecked**. Title: `kouka-private-ro-2026-12-06`.
2. **Confirm fingerprint** matches `SHA256:2kejcbXYFozc7ez66bZs8SHw/zDknI//Xkwg6m4dnlM`.
3. **Store private key** only in founder secret store / operator env; never commit; never paste into chat.
4. **Revoke:** Deploy keys page → Delete the key; remove private key from all hosts; issue a new key pair; update this table.
5. **PAT revoke (immediate):** any PAT that appeared in conversation on 2026-12-06 is revoked; confirm jobs fail closed; issue new fine-grained PAT only if deploy key is insufficient, with minimum scopes, never pasting into chat.

## Scopes

| Resource | Minimum scope | Notes |
| --- | --- | --- |
| `kouka` (public) | `contents: write`, `issues: write`, `pull_requests: write` | Harness, docs, scorecard |
| `kouka-private` | Deploy key **read-only** for agent/CI; founder write | Corpus, gold, prompts, seals, finetune |
| Provider APIs | inference only | Prefer zero-data-retention endpoints |

Fine-grained PATs are preferred over classic tokens when a PAT is unavoidable. Do not grant `delete_repo`, org admin, or unrelated repo access.

## Rotation

- Rotate GitHub PATs at least every 90 days, or **immediately** after any paste into chat, logs, CI output, or a ticket.
- Treat any token that has appeared in a conversation or screenshot as **compromised**: revoke it, then issue a replacement (prefer deploy key for private read).
- Provider keys: rotate on the same cadence; revoke on suspicion of exposure.

## Revoke procedure (general)

1. Revoke the token/key at the issuer (GitHub or provider console).
2. Confirm automated jobs fail closed (no silent fallback to an old secret).
3. Issue a new credential with the minimum scopes above.
4. Update only the operator environment / secret store — never commit the new value.
5. Record the rotation date here (public summary) and in the private ops log (kouka-private).

## Denylist and private data

Private paths (`private_gold`, `calibration`, `regression`, `corpus`, `prompts`, `config`, `finetune`, `seals`) must never appear in the public repo. Pre-commit and CI denylist enforce this. Engineer validation of gold items is by ID and rule codes only.

## Reporting

Suspected credential exposure or private-data leakage: revoke first, then record in kouka-private and notify the founder.
