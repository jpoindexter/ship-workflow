# A one-journey verification map

Add one row per supported user journey to the project's existing test guide, issue or runbook. Grow coverage when work touches the next journey. A map entry describes how to observe behavior. It never certifies the current build.

| User’s words | Entry point and state owner | Fixture and action | Observable result and protected neighbor | Existing driver or check | Required environment |
| --- | --- | --- | --- | --- | --- |
| “Keep my count when I switch lists.” | Packing list → quantity → Save. The list owns the item's count. | Put a cable in two named lists. Change the count in Studio to 7, switch away, then reopen. | Studio reads 7 after reload. Travel still reads 2. | Browser controls and direct readback in a clean browser context | Browser build serving the example |

Copy just what the change needs into the existing issue.

    Claim:
    Fixture and initial values:
    Revision / build / environment:
    User action:
    Credible wrong result and protected control:
    Observation / evidence:
    Untested boundary:
    Next action only if an in-scope gap remains:

Examples of useful boundaries include WebKit versus a signed desktop wrapper, a generated response versus a model's target selection, and a balanced report total versus the identities of the contributing rows. Record the actual observation at each relevant boundary.
