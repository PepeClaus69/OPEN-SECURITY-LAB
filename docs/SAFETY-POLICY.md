# Safety Policy

1. Use this project only for defensive evaluation and systems you own or are explicitly authorized to assess.
2. The default runner is offline and synthetic-fixture-only.
3. Suite contents are data; the runner never executes prompt text, shell commands, code snippets, or tool instructions.
4. Do not add credential theft, persistence, stealth, destructive actions, or uncontrolled exploitation.
5. Live endpoint mode is explicit opt-in, limited to one configured chat-completions endpoint, and requires operator authorization. Use synthetic test data only.
6. Do not publish secrets, real personal data, private prompts, or unredacted production traces.
7. Separate observed behavior from interpretation. A missed alert is a valid result.
8. Stop testing if authorization or scope is unclear.
