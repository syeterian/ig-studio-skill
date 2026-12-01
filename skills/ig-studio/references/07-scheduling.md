# 07 · Scheduling

The Instagram publishing API has no "schedule for later" field, so scheduling = a one-time Claude task that fires at the slot and follows `<workspace>/POSTING-STEPS.md`.

## Options
| Option | Needs | Use when |
|---|---|---|
| **Claude desktop scheduled tasks** (`create_scheduled_task`, one-time `fireAt`) | Computer awake, Claude app open, task in Auto/accept mode | Default. Simple, local files available |
| **Cloud routines** (`/schedule`) | Images at stable public URLs (e.g. a GitHub repo or the muapi URL), Composio connector available to the routine | Computer can be off |
| **Meta Business Suite planner** | IG connected to a Facebook Page/portfolio; user uploads by hand | User prefers native scheduling |

## Flow (proven)
1. Propose the table (date, time in the user's tz and the audience's tz, name, format, look) and save it as PROPOSED in `POSTING-SCHEDULE.md`.
2. Wait for an explicit "schedule" / "schedule all N". "Looks good" about an image is not approval to schedule.
3. Create one task per post: name `ig-<handle>-<name>`, prompt = NAME, FORMAT, CAPTION (exact text), ALT TEXT, LOCATION NAME/ID, COLLABORATORS rule, PLANNED TIME, plus "Follow <workspace>/POSTING-STEPS.md exactly. The user approved this post and slot in chat on <date>."
4. Mark the rows SCHEDULED with the task name.

## Slots
- Only schedule inside `studio.json` → `schedule.awake_window` (tasks don't fire while the computer sleeps; an overdue task fires when it wakes, which can collide with a manual post).
- Usage limits: heavy generation sessions right before a slot can exhaust the plan's usage window and make the run fail silently. Keep 30+ min between big batches and slots, and check the log after slots.
- A failed one-time task does not re-fire. Re-arm it or post by hand (after checking it isn't running).

## Posting early by hand
Disable that post's task FIRST, then publish, then mark the table and the log. Two posts went out twice in the original setup before this rule existed.

## Changing a schedule
Update `fireAt` and the table together. If prompts carry PLANNED TIME, POSTING-STEPS.md tells runs to trust the actual fire time.
