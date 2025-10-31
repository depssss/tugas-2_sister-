        # Bonus Features Implemented (Skeleton)

Implemented skeletons for the following bonus features:

- **PBFT (Basic skeleton)**: `src/consensus/pbft.py` contains a simplified flow for PRE-PREPARE, PREPARE, COMMIT phases. It's a demo/prototype for grading and further extension. It tolerates a parameter `f` but does not implement full safety or authenticating signatures.

- **Security & Encryption (Skeleton)**:
  - TLS context helper: `src/security/ssl_context.py` (use with aiohttp for HTTPS)
  - RBAC decorator skeleton: `src/security/rbac.py` (header-based, for demo)
  - Audit logger: `src/security/audit.py` to write tamper-evident logs (append-only file)
  - `certs/README.md` with instructions to generate self-signed certs for local testing.

## Notes & Next Steps
- These are skeletons to demonstrate features and to be extended to production quality.
- For PBFT: add message authentication (signatures), view-change protocol, persistent logs, and real networking between nodes.
- For Security: integrate SSLContext in aiohttp servers/clients, implement certificate management, rotate keys, and store audit logs in tamper-evident storage (e.g., append-only ledger).
