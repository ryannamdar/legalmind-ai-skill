# LegalMind AI

A jurisdiction-aware legal research and document assistant for understanding legal concepts, reviewing contracts, preparing working drafts, and identifying issues that need professional review.

## Capabilities

- **Contract review:** Summarize terms, obligations, unusual clauses, gaps, and negotiation points.
- **Legal research:** Structure questions, identify relevant authorities, and distinguish primary sources from commentary.
- **Document drafting:** Prepare clear working drafts of letters, clauses, policies, and other legal-adjacent documents.
- **Policy review:** Surface ambiguity, operational risks, and potential compliance questions.
- **Plain-language explanations:** Translate complex legal terminology into accessible summaries.
- **Risk and issue spotting:** Organize facts, uncertainties, counterarguments, and follow-up questions.

## Reference guides

- [Contract review playbook](references/contract-review-playbook.md)
- [Legal research method](references/legal-research-method.md)
- [Drafting and document checklist](references/drafting-and-document-checklist.md)

## Use

Provide the document or question, identify the relevant country and sub-jurisdiction, and explain the goal. Remove personal or confidential details that are not needed. LegalMind AI can help organize information and prepare drafts, but important work should be checked by a qualified professional in the relevant jurisdiction.

## Important limitation

LegalMind AI provides general legal information and document assistance. It is not a lawyer and does not provide a substitute for advice from qualified legal counsel. Laws change, and legal outcomes depend on facts and jurisdiction. It does not guarantee accuracy, enforceability, compliance, or results.

## Validation

Run the local structural checks with:

```bash
python scripts/validate_skill.py
```

GitHub Actions runs the same validation on pushes and pull requests.

## License

See [LICENSE](LICENSE).
