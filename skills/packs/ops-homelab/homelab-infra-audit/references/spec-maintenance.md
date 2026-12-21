# Spec maintenance after an audit

Load this when a decision changed (version, build tool) or when existing code is reviewed against its spec. Worked examples: `spec-migration-and-code-review.md`.

### Spec version migration

When the user changes a technology decision (e.g., Java 21→25, Boot 3.x→4.1,
Maven→Gradle), update ALL spec documents to match — not just the ones you wrote.

**Technique:**
1. `grep -rn -i "<old-version-patterns>" <spec-root> --include="*.md"` to find
   every reference. Cast a wide net: version strings, tool names, artifact IDs,
   image tags, file paths.
2. Update in priority order: ADRs (full rewrite of the decision entry, not just
   the index line) → SAD component tables → requirement docs (business objective,
   user stories) → architecture overviews → READMEs → CI/CD configs (build
   commands, Dockerfiles, repo structure, artifact paths).
3. When build tool changes (Maven→Gradle), update: CI YAML commands
   (`./mvnw compile`→`./gradlew compileJava`), Dockerfile base images
   (`maven:3.9-eclipse-temurin-21`→`eclipse-temurin:25-jdk-alpine`), artifact
   paths (`/target/*.jar`→`/build/build/libs/*.jar`), repo structure
   (`pom.xml`→`build.gradle`, `mvnw`→`gradlew`), local testing commands.
4. Final grep sweep to confirm zero stragglers.

**Pitfall:** Historical meeting minutes are records of what was discussed at the
time — do NOT rewrite them to match new decisions. They are immutable history.

### Existing-code-vs-spec gap analysis

When the user hands you an existing project to review against the specs:

1. Read EVERY config file: build config, all application profiles (base/dev/prod),
   docker-compose, Dockerfile, and all Java source relevant to the spec.
2. Compare each spec requirement against the actual implementation.
3. Categorize: ✅ aligned / 🔴 must-fix (blocks deployment) / 🟡 nice-to-have.
4. Identify the biggest decision point (usually a version mismatch) and present
   options with trade-offs.
5. **Ask the user which direction** to resolve mismatches — don't assume
   "downgrade the code" or "upgrade the specs." They may have already decided
   but forgotten to tell you (happened this session: "lol, yes, i forgot to
   tell you").

**Pitfall:** When writing per-service spec docs, double-check frontmatter
`project_name` / `project_id` matches the service. Copy-paste from a sibling
service leaves the wrong name in the YAML frontmatter.

See `references/spec-migration-and-code-review.md` for the full reference with
concrete examples from the Panomete Platform migration.
