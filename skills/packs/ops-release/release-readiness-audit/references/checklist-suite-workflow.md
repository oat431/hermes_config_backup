# Auditing a checklist, or a folder of them

### Existing DevOps / Release Checklist Audit

When auditing an existing release or deployment checklist, distinguish two questions:

1. **Lifecycle coverage:** Does it cover versioning, build, promotion, migration, rollout, verification, rollback, communication, and review?
2. **Release-gate maturity:** Does it require evidence, artifact identity, approvals, risk decisions, health thresholds, recovery choices, and an auditable closeout?

Do not label a checklist merely as a “low-risk checklist” because it lacks mature gate mechanics. State clearly whether it is a strong full-lifecycle baseline, a sufficient standalone production gate, or suitable for regulated/mission-critical use. If it already covers the lifecycle, recommend improving the canonical checklist with risk overlays and evidence rather than creating a separate low-risk checklist.

Audit workflow:

1. Read the target checklist and all linked/domain checklists.
2. Inspect internal links and sibling notes for naming and ownership consistency.
3. Audit artifact identity: release/version, commit SHA, build ID, artifact digest, SBOM, signature, provenance, and build-once/promote-same-artifact.
4. Audit operational controls: deployment strategy, exposure strategy, health model, promotion/abort criteria, observation window, rollback/forward-fix, and handoff.
5. Audit stateful changes: schema compatibility, migration locking/backfill, data validation, and explicit restore/forward-fix decisions.
6. Audit risk scoping: do not let user count or “POC/internal” labels override internet exposure, sensitive data, production credentials, business criticality, RTO/RPO, regulation, or blast radius.
7. Check for platform assumptions in documents claiming to be framework-agnostic; move commands into platform-specific runbooks.
8. Use current authoritative sources when the user asks for a full-scale or best-practice assessment; prefer Google SRE, DORA, SLSA, NIST SSDF, and platform safe-deployment guidance.
9. Report findings with line references and severity. Do not modify the user’s file during an audit unless explicitly asked.

For the reusable audit checklist and research notes, see `references/release-checklist-audit.md`.

### Microservice Checklist Suite Audit

When auditing a microservice checklist folder, exclude implementation-specific overlays (for example, `spring-boot/`) unless the user explicitly includes them. Treat the root notes as a coordinated suite rather than seven unrelated documents.

Audit workflow:

1. Inventory every root note, line count, checklist count, and excluded subfolder; report the exact scope.
2. Read every in-scope note before judging completeness. Inspect all Obsidian wikilinks and relative Markdown links against the actual vault paths; broken links are release-safety defects because they hide the detailed control.
3. Establish canonical ownership: the system/infrastructure checklist should own architecture-level decisions, while gateway, authentication, load balancing, data/messaging, observability, and resilience notes own their detailed gates. Flag duplicated rules that can drift.
4. Reconcile cross-note trust boundaries and guarantees, especially gateway JWT validation versus service-level authorization, JWKS discovery, health-check semantics, retry ownership, fallback safety, and delivery guarantees.
5. Separate platform-neutral outcomes from platform overlays. Docker Compose, Kubernetes, VM/systemd, service mesh, and managed-cloud controls must be conditional or linked overlays, not universal requirements in a framework-agnostic checklist.
6. Replace absolute rules and arbitrary defaults with a decision field: selected option, rationale, evidence, owner, N/A reason, exception approver, and review/expiry date. Examples such as timeout values, replica counts, service-count thresholds, SLOs, and resource sizes are starting points, not universal policy.
7. Audit security claims against current authoritative guidance: issuer metadata and `jwks_uri`, algorithm allowlists, PKCE, token lifecycle/revocation, password policy, trusted proxy headers, and defense-in-depth authorization.
8. Audit messaging claims for delivery semantics, idempotency, outbox/replay behavior, saga compensation, broker HA/security/retention, and the distinction between at-least-once, effectively-once, and true exactly-once boundaries.
9. Audit observability for metric cardinality, correlation-context availability, telemetry privacy/retention, alert ownership, and collector failure—not only the presence of logs, metrics, and traces.
10. Audit resilience for retry amplification, deadline propagation, circuit-breaker applicability, safe versus unsafe fallbacks, backpressure, load shedding, and measurable failure scenarios.
11. Produce a folder-level verdict plus file-level P1/P2/P3 findings, with line references, concrete corrections, cross-file contradictions, missing controls, and a clear statement that no files were modified unless explicitly requested.
12. If editing is explicitly approved, apply coordinated changes only to in-scope root notes, then verify frontmatter/version, zero unresolved links, no stale relative Markdown links, no leftover contradictory patterns, and unchanged hashes/sizes for excluded folders.

For the reusable microservice-suite audit matrix and research anchors, see `references/microservice-checklist-audit.md`.
