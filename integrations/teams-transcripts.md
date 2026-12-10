# Teams transcripts into your intake folder, automatically

Recurring meetings (standups, syncs, steering) are where most program decisions happen. This guide sets up a
Power Automate flow that, on a schedule, finds the newest transcripts for the Teams meetings you list by **meeting ID**
and saves each one as a `.vtt` file in your repository's `00-intake/transcripts/` folder. Your agent's intake scan
(or you, with "Process intake") takes it from there, with a readback before anything is written.

Teams doesn't save transcripts as files on its own, so a flow like this is the usual way to collect them.

> **Your agent can walk you through this.** It fills in your meeting IDs, folder path and schedule from the setup
> answers (questions 28 to 30). The steps below are what you click in Power Automate. Connector screens change over
> time, so names may differ slightly in your tenant. Test with one meeting before adding the rest.

## Before you start

| Check | Why |
|---|---|
| You have a Microsoft 365 work or school account with Power Automate. | The flow uses standard connectors (Microsoft Teams, OneDrive for Business or SharePoint). No premium connector is needed for this design. |
| **You are the organizer** of each meeting you list, or the flow runs under the organizer's account. | Transcripts belong to the meeting and are reached through the organizer. One flow per organizer is the simple pattern. |
| Transcription is allowed by your Teams policy and **turned on for the meeting**. | In the series' meeting options, turn on automatic recording and transcription if your policy allows it; otherwise someone starts transcription in each meeting. |
| Participants know transcripts are kept. | Teams shows a banner, but say it once in the meeting too, and follow your organization's retention rules. |
| Your repository's location is reachable from Power Automate (SharePoint or OneDrive). | If your repository lives in Git, point the flow at a OneDrive or SharePoint folder that your intake scan also reads. |

**Find each meeting ID:** open the meeting invite and look under *Meeting ID* (for example `123 456 789 012`). Remove
the spaces when you enter it: `123456789012`. A recurring series keeps the same meeting ID for every occurrence.

## Build the flow (about 20 minutes)

1. **Create a scheduled cloud flow.** In Power Automate: *Create → Scheduled cloud flow*. Name it
   `<Program> transcripts to intake`. Set it to run daily at a time after your last listed meeting usually ends
   (for example 6:30 PM), or several times a day if you want transcripts sooner.

2. **List your meetings.** Add *Initialize variable*: name `meetings`, type **Array**, value:

   ```json
   [
     { "name": "weekly-steering", "id": "123456789012" },
     { "name": "eng-sync",        "id": "987654321098" }
   ]
   ```

   Use short lowercase names; they become part of the file name.

3. **Loop over the meetings.** Add *Apply to each* over `variables('meetings')`. Inside it:

   1. **Find the meeting.** Add the Teams action **Send a Microsoft Graph HTTP request**.
      - Method: `GET`
      - URI: `https://graph.microsoft.com/v1.0/me/onlineMeetings?$filter=joinMeetingIdSettings/joinMeetingId eq '@{items('Apply_to_each')?['id']}'`

   2. **Keep its ID.** Add *Compose* named `meetingId` with:
      `first(body('Send_a_Microsoft_Graph_HTTP_request')?['value'])?['id']`

   3. **List its transcripts.** Add the Teams action **List meeting transcripts** for `outputs('meetingId')`.
      (If your connector doesn't show it, use another Graph request: `GET https://graph.microsoft.com/v1.0/me/onlineMeetings/@{outputs('meetingId')}/transcripts`.)

   4. **Keep only new ones.** Add *Filter array* on the transcript list with the condition
      `createdDateTime` *is greater than* `addHours(utcNow(), -26)`. Match the hours to your schedule, with a little overlap.

   5. **Save each new transcript.** Add *Apply to each* over the filtered list. Inside it:
      - Teams action **Get meeting transcript content** for the meeting and transcript ID, in VTT format.
        (Use this action rather than a raw Graph request: the content is VTT text, not JSON, and the generic request
        action can fail trying to parse it.)
      - **Create file** (OneDrive for Business or SharePoint):
        - Folder: `<your repository>/00-intake/transcripts`
        - File name: `@{items('Apply_to_each')?['name']}-@{formatDateTime(items('Apply_to_each_2')?['createdDateTime'],'yyyy-MM-dd-HHmm')}.vtt`
        - Content: the transcript content from the previous step

4. **Optional: tell yourself.** Add a Teams *Post message in a chat or channel* to yourself: "Transcript for
   <meeting> is in intake."

5. **Save and test.** After the next occurrence of one meeting (give Teams a few minutes after it ends), run the flow
   manually. Check that the `.vtt` file appears in `00-intake/transcripts/`. Then ask your agent to "Process intake".

## If something goes wrong

| What you see | Likely cause |
|---|---|
| The first Graph request returns an empty `value` | The meeting ID has spaces or a typo, or you're not the organizer. |
| The transcript list is empty | Transcription wasn't on for that occurrence, or it ended only minutes ago. Try again later. |
| 403 or "forbidden" | Your organization restricts transcript access. Ask your Teams or Microsoft 365 administrator. |
| The same transcript arrives twice | Your filter window overlaps two runs. Shorten it, or add a *Get file metadata* check before *Create file*. |
| Channel meetings don't work | Some transcript APIs don't cover channel meetings. Use a scheduled meeting invite instead. |

## Keep it governed

- The flow only **collects** files. It never writes to the program's record. Your agent reads each transcript, proposes
  updates in a readback, and writes only what an approver accepts.
- Transcripts can contain personal and sensitive remarks. Keep `00-intake/` permissions as tight as the rest of the
  repository, and move processed files to `00-intake/processed/` (or delete them if your retention rules say so).
- Record the flow in your repository: add it to `10-skills/jobs/README.md` with its owner, schedule and meetings.

## Other meeting tools

- **Zoom:** cloud recordings can produce a transcript file. Use Zoom's own automation or your integration platform to
  copy new transcripts into the intake folder.
- **Google Meet:** transcripts are saved as Google Docs in the organizer's Drive. A small Apps Script or your
  integration platform can copy new ones into the intake folder.
- **Anything else, or by hand:** download the transcript after the meeting and drop it into `00-intake/`. The loop works
  the same way.

These notes are a starting point. Check the current options in your own tools before you build.
