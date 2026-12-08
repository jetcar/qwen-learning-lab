# Understanding corrections

Coordinator-authored corrections for structured intent slots. This store is
external to Qwen: it never changes model weights and never lets the model choose
an action.

- `schema.json` is the closed entry schema. Additional properties are forbidden
  at every level, and a correction may only change `kind`, `product`, `version`
  or `operation`.
- `entries/*.json` are loaded in sorted file order by
  `lab.intent_corrections.load_entries`.
- `status=candidate` entries are an audit trail only and are never applied.
- `status=verified` entries with `usage=post_normalize` may be applied by
  `lab.intent_corrections.apply_corrections`.
- `usage=few_shot` entries are reserved for a future prompt-assembly path and
  are ignored by the post-normalization applier.
- Every entry needs literal text trigger evidence and recorded observation
  cases. An entry can never add tools, plans, permissions, commands or actions.

At this stage all three stored entries are `candidate`; nothing here is wired
into default routing.
