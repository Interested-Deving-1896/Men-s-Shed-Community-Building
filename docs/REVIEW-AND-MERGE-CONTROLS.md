# Proposed Review and Merge Controls

**Status:** Proposed repository-maintenance procedure; not yet independently reviewed or adopted.  
**Scope:** Changes to this GitHub repository only. This document does not create policy for the Cowichan Men's Shed, authorize operational activity, or speak for Shed members or leadership.

## 1. Purpose

The project has experienced pull requests being merged despite descriptions requiring independent review. Passing CI demonstrates that configured automated checks passed; it does not establish independent review, Shed approval, legal compliance, safety approval, or community consent.

This proposal defines a minimum review process and the GitHub controls that repository maintainers should consider enabling after independent review and explicit settings authorization.

## 2. Minimum pull-request process

1. Make changes on a topic branch. Do not commit directly to `main`.
2. Open a pull request with a clear purpose, scope, affected files, validation evidence, known limitations, and any governance or operational dependencies.
3. Keep the pull request in draft until its author considers the proposed change ready for review.
4. Before merge, obtain at least one approval from a reviewer who is independent of the author and did not author the proposed changes.
5. The reviewer must inspect the current proposed diff and relevant evidence. An approval of an earlier head does not cover later changes; request renewed review after material updates.
6. Resolve or explicitly disposition all review conversations. A requested-changes review must not be treated as approval.
7. Require the repository's documentation and unit-test workflow to pass for the exact proposed head.
8. Do not merge when independent review is unavailable, approval is absent or stale, required checks fail, or a material governance question remains unresolved.

The author may explain, revise, and respond to feedback, but must not approve their own pull request or treat their own review as independent approval. Automated agents and CI results are not substitutes for a human reviewer.

## 3. Recommended GitHub repository controls

After this proposal is independently reviewed and an authorized repository administrator explicitly approves the settings change, configure a ruleset or branch protection for `main` that:

- requires pull requests before changes reach `main`;
- requires at least one approving review from someone other than the author;
- dismisses stale approvals when new commits are pushed, or otherwise requires approval of the latest reviewable push;
- requires the `Validate documentation and safeguards` status check;
- requires conversations to be resolved before merging;
- blocks force pushes and branch deletion;
- prevents routine administrator bypass where GitHub makes that control available and appropriate.

The exact status-check context must be confirmed from a current successful workflow run before it is entered into repository settings. Do not guess the check name or configure a rule that leaves the repository unable to merge.

## 4. Scope and exceptions

- Repository review controls govern Git changes only. They do not authorize Shed policies, public statements, partnerships, fundraising, facility access, tool use, member-data collection, or other real-world activities.
- Changes affecting safety, privacy, accessibility, cultural material, Indigenous engagement, governance, or operational guidance require the relevant qualified or authorized human review in addition to ordinary code review.
- A merge-control exception must not be used to bypass independent review for convenience. If an urgent security response requires an exception, document the reason, exact scope, accountable human decision-maker, and subsequent independent review without publishing secrets or sensitive incident data.
- No reviewer should be invented, assigned without authorization, or represented as having approved work when GitHub has no recorded approval.

## 5. Current repository observations

As checked on 2026-12-30:

- GitHub reported the `main` branch as unprotected.
- The repository had no open pull requests or issues at the time of this check.
- Pull requests #4 and #5 were merged without recorded independent reviews, despite their review requirements.
- The documentation workflow is configured with `contents: read` and runs unit tests plus the offline documentation validator.

These observations are point-in-time evidence, not a guarantee of current repository settings. Recheck the branch rules, workflow context, and review records before relying on them.

## 6. Adoption and implementation gates

This document remains a proposal until:

1. an independent human reviewer examines this change and its implications;
2. an authorized repository administrator decides whether to adopt the repository-level procedure;
3. any repository settings change receives separate explicit authorization and is verified after application; and
4. the Shed's authorized members separately decide any matter that concerns the Shed itself.

No setting is changed by this proposal. No FSA registration, mirror propagation, workflow activation, external communication, or operational action is authorized by it.

## 7. Follow-up audit — 2027-01-01

A subsequent read-only check found that pull request #6, which introduced this proposal, was merged at 2027-01-01T01:24:01Z. GitHub's pull-request review endpoint returned no submitted reviews for #6, and the pull request description itself required independent human approval before merge. This is an additional recorded instance of the review-control gap; the merge must not be interpreted as independent approval or adoption of this proposal.

The same review endpoint returned no submitted reviews for pull requests #4 and #5, which were also merged despite their stated review requirements. Passing the documentation workflow demonstrates only that the configured automated checks passed; it does not remedy the absence of independent human review.

The branch-protection endpoint could not be read through the available GitHub integration (HTTP 403, resource not accessible by integration). Therefore, this audit does not assert the current protection state of `main`. An authorized administrator should inspect the repository's current rules directly in GitHub before relying on or changing them.

The FSA template-consumer entry for this repository remains explicitly `disabled: true`; no propagation or activation is authorized by this follow-up. This audit is a factual repository-maintenance record only. It does not adopt the proposed procedure, establish Shed policy, or authorize real-world activity.


## 8. Follow-up audit — PR #7 — 2027-01-01

A read-only check after the prior follow-up found that pull request #7, which added the preceding audit section, was merged at 2027-01-01T22:50:12Z. GitHub's pull-request review endpoint returned no submitted reviews for #7, although its description explicitly required independent human approval before merge. The post-merge documentation workflow completed successfully, but that result is evidence only of the configured automated checks.

This is a further instance of a pull request being merged without the independent review required by its own description. It does not constitute independent approval, adoption of this proposal, or authorization to change repository settings or undertake Shed activity. The review-control gap therefore remains unresolved.

The current FSA consumer configuration was re-read from its main branch and continues to mark this repository `disabled: true`. No FSA propagation or activation was performed. This audit records repository evidence only; it does not establish Shed policy or authorize real-world activity.
