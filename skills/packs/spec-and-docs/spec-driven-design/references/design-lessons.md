# Two designs that had to be redone

## A platform of three services (gateway, sign-in, discovery)

Eleven documents, written from the requirements alone. Then someone asked what was already running.

| Assumed | Real |
|---|---|
| Empty server | Proxy, tunnel, PostgreSQL, Valkey, monitoring and firewall already there |
| Gateway on ports 80 and 443 | Nginx is the edge; the gateway sits behind it on an internal port |
| A local domain | A real domain with a subdomain per service |
| All routes through the gateway | Foundation services on subdomains, business APIs through the gateway |
| Its own PostgreSQL | The shared one, plus one database |
| Rate limits in memory | Valkey was already running |
| Self-signed TLS | TLS ends at the tunnel provider |
| A wrapper around sign-in | Keycloak *is* the service; the gateway checks tokens itself |

Ten of eleven were rewritten. What worked in the repair:

- One list for the requirements owner: 13 files, exact text, severity, and the nine decisions behind it.
- Opening the updated files before trusting "I updated them". The text had changed; three version tags and two cross-references hadn't.
- The same version number across requirements and design, so everyone knew which belonged together.

## One small bot with a web page

Simple project, seven corrections:

| Correction | Documents touched | Lesson |
|---|---|---|
| It runs on the server, not on the Windows PC | 5 | Verify the machine first |
| Ports from the registry, not 8080 and 3000 | 4 | Read the registry |
| A public name with the project in it | 4 | Ask; don't pick |
| Next major version of the web framework | 4 | Read the migration notes, then edit |
| Zero-point viewers hidden from the board | 2 | Change the criterion too, and only the endpoint that needs it |
| Access tokens removed from the table | 3 | Don't store what can be fetched again |
| Document numbers mean a type, not a sequence | 7 | Learn the house convention first |

It also showed what *not* to do for a small project: two rounds of questions were enough, minor versions weren't worth asking about, and the answers were not the defaults an agent would have guessed. So offer options.
