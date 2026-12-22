# Short checklists to tick

A reference checklist explains. A launch checklist gets ticked. Keep both, in the same folder.

| | Reference | Launch |
|---|---|---|
| Length | 100 to 300 lines | about 40 to 50 items |
| Holds | why, examples, versions | `- [ ] Short action → [[note]]` |
| Leaves out | nothing | code, tutorials, version details |

## Families

One general list per kind of system is the agreement. Lists for a framework come on top of it:

```text
api-checklist/
  API Launch.md         tick this first
  spring-boot-api.md    what Spring Boot adds
  fiber-v3-api.md       what Fiber adds
```

- The framework list starts by naming the general one and repeats none of it.
- Same section order and the same closing quick check in every list of the family.
- Links go both ways: the general list names its framework lists.
- No version numbers, except lasting ones ("TLS 1.2 or newer").
- **Compare the siblings afterwards.** If one gained a section on API documentation or form validation, do the others need it?
- Forms: checked in the browser for the person, on the server for safety. Lists often miss one.

Names of packages and functions are checked at the source (`live-source-checks.md` in `vault-audit`), never written from memory. Count items with a command, after the last edit. Whether a list is complete: `checklist-audit`.
