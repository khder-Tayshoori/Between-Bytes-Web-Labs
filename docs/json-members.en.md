# Duplicate JSON members
Open Code flaws → Duplicate JSON members across validation and use. Keep document as a string so repeated members survive editing.

1. Send `{"mode":"preview"}` to fixed; revision stays zero.
2. Submit `{"mode":"preview","mode":"commit"}` to weak, then identical text to fixed. Inspect validator_mode, consumer_mode, operation_applied, revision and actual HTTP status.
3. Reverse order; try a single commit, an unknown member and invalid JSON. Explain each denial rather than treating arbitrary errors as success.
4. Save reasoning and export evidence. Completion requires weak effect, matching fixed rejection and a valid preview. Hint/comparison views alone do not complete the challenge.

Member parsing and dictionary construction are real. The operation increments an in-memory revision only; no host files, real accounts or external services. Fixed rejects duplicates with 422 before mutation. This flat bounded schema is not a general JSON validator or a claim about all intermediaries. Unlike GET parameter pollution, this exercise keeps duplicate members within JSON text and uses two local consumers.

Primary reference: https://www.rfc-editor.org/rfc/rfc8259#section-4 . RFC 8259 recommends unique object member names and describes differing parser behavior for duplicates. Original MIT code/prose, no specification text copied.
