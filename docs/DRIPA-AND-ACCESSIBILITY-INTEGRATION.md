# DRIPA and Accessibility Integration

**Status:** Proposed integration contract; documentation-only.  
**Project:** Cowichan Men's Shed Community Building.  
**Upstream reference:** [FSA DRIPA policy-reference integration, draft PR #1561](https://github.com/Interested-Deving-1896/fork-sync-all/pull/1561).

## 1. Purpose

Connect this project's Indigenous-engagement safeguards to FSA's existing DRIPA work in its Accessibility engines, while keeping local decisions, relationships, and responsibilities with the Cowichan Men's Shed and the relevant Indigenous people and governing bodies.

This is a reference and governance integration. It does not make this repository an official Shed record, establish a partnership, or automate consultation or engagement.

## 2. Keep the frameworks distinct

- **DRIPA** is British Columbia's *Declaration on the Rights of Indigenous Peoples Act* (SBC 2019, c. 44), a provincial legal framework concerning implementation of the UN Declaration.
- **UNDRIP** is the United Nations Declaration on the Rights of Indigenous Peoples. It is not interchangeable with the provincial statute.
- **Disability accessibility** (including applicable accessibility requirements, accessible communications, and relevant web standards such as WCAG) is a distinct workstream. DRIPA metadata validation does not test disability access or WCAG conformance.
- **Cultural safety, respectful relationships, consent, Indigenous data governance, and community protocols** require human-led work. They cannot be inferred from a policy catalogue or a passing software test.

Do not use this repository or FSA output to make legal conclusions about whether DRIPA applies to a particular private organization, activity, relationship, or decision. Obtain qualified advice where that question matters.

## 3. What the FSA DRIPA engine contributes

The FSA draft integration uses an offline, source-attributed policy-reference catalogue and validator. Its intended role is to preserve source provenance, distinguish the statute from implementation material and Indigenous-government perspectives, and keep dated government policy statements separate from enacted law.

Relevant upstream implementation:
- [FSA PR #1561](https://github.com/Interested-Deving-1896/fork-sync-all/pull/1561) — draft and unmerged at the time this document was prepared.
- [DRIPA catalogue validator](https://github.com/Interested-Deving-1896/fork-sync-all/blob/ff803e44165111cb424587aaa25b6f508bf696ea/scripts/dripa_policy_catalog.py) — offline metadata validation only.
- [British Columbia policy-reference fixture](https://github.com/Interested-Deving-1896/fork-sync-all/blob/ff803e44165111cb424587aaa25b6f508bf696ea/fixtures/dripa/bc-policy-catalog.json) — source-attributed reference data with dated status distinctions.

The validator explicitly does **not** interpret law, assess legal compliance, contact Indigenous governments, or infer identity, Nation membership, consent, consultation outcomes, or title. It is not a cultural-safety assessment, an accessibility audit, or a consultation record.

Because PR #1561 is not merged, this project treats the upstream implementation as a proposed dependency, not an available or activated production service. Recheck its branch, review status, source currency, and legal status before relying on it.

## 4. Local Indigenous-engagement workstream

The Cowichan Men's Shed's public website expresses interest in Indigenous carvers and mentors. That public statement is an expression of interest only; it is not an invitation issued by any First Nation, permission to use cultural material, evidence of an existing relationship, or consent from any person.

Any future engagement should be designed and led with the appropriate people and communities, and should include:

1. **Relationship before activity:** seek guidance through appropriate, community-recognized channels; do not assume which Nation, person, or organization should speak for another.
2. **Invitation without pressure:** participation is voluntary. A person or community may decline, pause, set conditions, or withdraw without penalty.
3. **Specific, informed permission:** agree in advance on the purpose, audience, format, attribution, recording, storage, reuse, and any limits on sharing.
4. **Respect for protocols and authority:** ask what protocols apply rather than inventing or generalizing them. Do not treat one person's participation as authorization from a Nation or community.
5. **Fair compensation and recognition:** agree on payment, materials, expenses, credit, and decision-making before work begins. Do not presume that cultural knowledge or mentoring will be donated.
6. **Control over cultural material:** do not copy, publish, adapt, train on, or commercially reuse designs, stories, language, teachings, images, recordings, or other knowledge without specific authorization from the appropriate rights-holders.
7. **Safe data stewardship:** collect as little as possible. Respect community direction about ownership, access, retention, storage location, and deletion. Do not put sensitive engagement notes, identity information, consent documents, or cultural knowledge in this public repository.
8. **No tokenism or representation claims:** do not claim Indigenous endorsement, partnership, representation, or consultation based on an inquiry, attendance, one contributor, or an unconfirmed conversation.

The Shed's authorized leadership must approve any approach made in the Shed's name. The relevant Indigenous participants and communities retain their own authority over their participation, knowledge, protocols, and permissions.

## 5. Accessibility workstream alongside DRIPA

Treat accessible participation as a related but separate design responsibility. When the Shed chooses to develop activities or public information, consider:

- plain-language and screen-reader-friendly digital information;
- keyboard navigation, meaningful headings, captions, contrast, and accessible document formats;
- physical access to facilities and workshop spaces, assessed locally;
- clear safety instructions and appropriate communication formats;
- options for different levels of experience, mobility, sensory access, and participation.

These are planning prompts, not a declaration that any facility, activity, or website currently meets a standard. Record accessibility requirements and evidence separately from DRIPA policy references.

## 6. Data and automation contract

FSA may, once its upstream change is independently reviewed and merged, validate public policy-reference metadata and repository documentation. It must not:

- identify or classify a person as Indigenous;
- infer Nation membership, title, authority, consent, or consultation;
- collect or score cultural knowledge, community participation, or relationship quality;
- generate invitations, send messages, publish claims, or create commitments in the Shed's name;
- store person-level engagement, consent, health, or safeguarding records in Git;
- mark the Shed or any activity legally compliant because a metadata check passes.

Any private records needed for a real relationship must remain under an appropriate, human-approved stewardship arrangement outside this public repository. The FSA validator's rejection of sensitive person-level fields is a safeguard to preserve, not a limitation to work around.

## 7. Integration stages and gates

| Stage | Work | Gate |
|---|---|---|
| 0 — Documentation | Maintain this contract and link to the FSA DRIPA reference | This draft PR and independent review |
| 1 — Source review | Recheck DRIPA, UNDRIP, government implementation material, Indigenous-government perspectives, and legal status | Human source review; no automated legal conclusion |
| 2 — Local listening | Ask authorized Shed leadership whether and how this workstream should proceed | Explicit Shed authorization; no presumption of Indigenous consent |
| 3 — Relationship design | Seek appropriate guidance and agree protocols, purpose, compensation, permissions, and data stewardship | Agreement from the relevant participants/rights-holders before activity |
| 4 — Accessible delivery | Co-design any approved activity and accessible information | Local safety/accessibility review and participant approval |
| 5 — Ongoing review | Revisit permissions, attribution, retention, and whether the relationship should continue | Periodic human review; withdrawal and correction routes remain available |

No stage advances automatically because CI passes, a catalogue validates, or a PR is merged.

## 8. Review questions

- Does the Cowichan Men's Shed want this workstream, and who is authorized to approve it?
- What local protocols or guidance should shape any approach, and who can appropriately advise on that?
- What accessible participation needs should be considered independently of DRIPA?
- What compensation, recognition, ownership, and reuse terms would be appropriate?
- What information must never be collected or published?
- Who is responsible for reviewing current legal and policy sources?

Until these questions are answered by the appropriate people, the workstream remains a carefully bounded proposal.
