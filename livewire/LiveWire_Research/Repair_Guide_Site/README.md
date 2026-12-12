# LiveWire Safe-Triage Site

This standalone page gives caption-sourced safety triage and a local repair log. It does not repair the motorcycle, connect to its electronics, clear DTCs, or establish a diagnosis. The log can record notes, mark them resolved only after technician verification, or remove notes from this browser.

## Run it

Open `index.html` in a current browser. There are no packages, server, or external JavaScript dependencies. The repair log is saved in this browser's local storage; it is not uploaded or synchronized.

## Safety and evidence limits

- The guide does not instruct users to open or probe the traction battery, work on high-voltage parts, bypass an interlock, defeat security, extract credentials, or ride a bike with unresolved faults.
- Video claims are linked to timestamps, but the source captions are machine-generated and may be inaccurate. Verify claims against the videos and follow official documentation and qualified service advice.
- Removing an item deletes only its local tracking note. Marking it resolved is only a record of technician verification; neither action changes the motorcycle.

## Line-by-line explanation of `index.html`

The line numbers below refer to the current `index.html`. Each source line is listed, including the HTML, CSS, JavaScript, and inline comments.

| Line | Explanation |
|---:|---|
| 1 | Declares the document as HTML5. |
| 2 | Opens the HTML document and declares English as its language. |
| 3 | Starts the metadata section. |
| 4 | Sets UTF-8 character encoding. |
| 5 | Makes the layout fit device screen widths. |
| 6 | Provides a short page description for browsers. |
| 7 | Sets the browser-tab title. |
| 8 | Starts the embedded CSS. |
| 9 | Sets global colors, font, and light color scheme. |
| 10 | Centers the page, limits its width, and sets spacing and line height. |
| 11 | Styles the header, main, and footer as matching cards. |
| 12 | Sets compact line height for headings. |
| 13 | Highlights the safety warning. |
| 14 | Makes labels and form controls full-width blocks with spacing. |
| 15 | Gives controls inherited fonts, padding, and rounded corners. |
| 16 | Styles the action buttons and pointer cursor. |
| 17 | Makes keyboard focus visible on buttons, selectors, and links. |
| 18 | Styles the recommendation output panel. |
| 19 | Emphasizes urgent caution text. |
| 20 | Styles each repair-log entry as a bordered card. |
| 21 | Arranges repair-log actions with spacing. |
| 22 | Adds spacing between list items. |
| 23 | Sets the color for small-print text. |
| 24 | Ends the CSS section. |
| 25 | Ends the document head. |
| 26 | Starts the visible page body. |
| 27 | Opens the header region. |
| 28 | Displays the page heading. |
| 29 | Describes the symptom-selection tool. |
| 30 | Displays the persistent high-voltage, security, and riding safety warning. |
| 31 | Closes the header region. |
| 32 | Opens the main content region. |
| 33 | Displays the symptom prompt heading. |
| 34 | Labels the symptom selector for accessibility. |
| 35 | Starts the selector used by the triage JavaScript. |
| 36 | Adds a blank initial choice so a symptom is selected deliberately. |
| 37 | Adds the no-power symptom choice. |
| 38 | Adds the no-charge symptom choice. |
| 39 | Adds the 12V/drain symptom choice. |
| 40 | Adds the warning or module-fault symptom choice. |
| 41 | Adds the access/security symptom choice. |
| 42 | Adds the post-repair symptom choice. |
| 43 | Closes the symptom selector. |
| 44 | Adds the button that requests safe triage. |
| 45 | Creates the initially empty, screen-reader-friendly results region. |
| 46 | Opens the repair-log region and connects it to its heading. |
| 47 | Displays the repair-log heading. |
| 48 | Explains that the log is local and that only technician-verified repairs should be marked resolved. |
| 49 | Starts the form for adding a tracking note. |
| 50 | Labels the issue-entry field. |
| 51 | Adds a required text input limited to 180 characters. |
| 52 | Adds the form's submit button. |
| 53 | Closes the add-note form. |
| 54 | Creates the accessible list where repair-log entries appear. |
| 55 | Closes the repair-log region. |
| 56 | Closes the main content region. |
| 57 | Opens the footer. |
| 58 | Displays the usage heading. |
| 59 | Advises which observations to share with a qualified technician. |
| 60 | Warns that captions may be inaccurate and do not establish a definitive root cause. |
| 61 | Closes the footer. |
| 62 | Starts the embedded JavaScript. |
| 63 | Comments that guidance is limited to conservative observations. |
| 64 | Starts the fixed set of reviewed symptom recommendations. |
| 65 | Defines no-power guidance, caption evidence, and a timestamped source URL. |
| 66 | Defines no-charge guidance and directs battery/charger work to professionals. |
| 67 | Defines the 12V concern and labels the reported drain as a video claim. |
| 68 | Defines warning/module guidance and protects diagnostic records. |
| 69 | Defines security/access guidance without bypass instructions. |
| 70 | Defines guidance for faults that remain after a repair or charge. |
| 71 | Ends the recommendation data object. |
| 72 | Finds the symptom selector in the page. |
| 73 | Finds the recommendation output region. |
| 74 | Registers the click handler for the triage button. |
| 75 | Looks up the guidance for the chosen symptom. |
| 76 | Prompts for a valid selection when none exists. |
| 77 | Clears the previous recommendation safely. |
| 78 | Creates a heading element for the recommendation. |
| 79 | Adds the recommendation title as plain text. |
| 80 | Appends the title to the output. |
| 81 | Creates a paragraph for the urgency statement. |
| 82 | Applies the urgent style to that paragraph. |
| 83 | Sets the caution text. |
| 84 | Adds the caution to the output. |
| 85 | Creates a list for next steps. |
| 86 | Adds every step as plain text in its own list item. |
| 87 | Appends the steps list. |
| 88 | Creates a heading for the caption evidence. |
| 89 | Labels the evidence as caption-based and requiring verification. |
| 90 | Appends the evidence heading. |
| 91 | Displays the episode/timestamp notes as plain text. |
| 92 | Creates a link element for the video reference. |
| 93 | Sets the timestamped source URL for the selected case. |
| 94 | Sets the link's user-facing label. |
| 95 | Prevents the new tab from controlling this page. |
| 96 | Opens the video reference in a new tab. |
| 97 | Adds the link after the evidence notes. |
| 98 | Closes the triage click handler. |
| 99 | Defines the local-storage key for the repair log. |
| 100 | Provides initial open log entries based on the newest video's reported unresolved concerns. |
| 101 | Loads previously saved notes, or uses the initial concerns when none are saved. |
| 102 | Finds the repair-log list in the page. |
| 103 | Saves the log in this browser's local storage. |
| 104 | Starts the function that redraws the displayed log. |
| 105 | Clears existing rows without interpreting user text as HTML. |
| 106 | Loops through each saved issue and its current list position. |
| 107 | Creates a list item for one issue. |
| 108 | Applies the repair-log card style. |
| 109 | Creates a paragraph for the issue description. |
| 110 | Adds the issue description as plain text. |
| 111 | Appends the description to the row. |
| 112 | Creates a paragraph for the issue status. |
| 113 | Shows either open/unverified or technician-verified resolved status. |
| 114 | Appends the status to the row. |
| 115 | Creates a container for the row's action buttons. |
| 116 | Applies the action-container style. |
| 117 | Creates the resolve/reopen button. |
| 118 | Prevents the button from submitting the add-note form. |
| 119 | Labels the button according to the current status and verification requirement. |
| 120 | Confirms technician verification before changing an open issue's status, then saves and redraws. |
| 121 | Adds the resolve/reopen button to the action group. |
| 122 | Creates a button for removing the tracking note. |
| 123 | Prevents note removal from submitting the form. |
| 124 | Labels the action as removal from this browser's log only. |
| 125 | Confirms that only the note is removed, updates local storage, and redraws the list. |
| 126 | Adds the remove button to the action group. |
| 127 | Adds the action group to the issue row. |
| 128 | Adds the completed row to the repair-log list. |
| 129 | Ends the loop over tracked issues. |
| 130 | Ends the log-rendering function. |
| 131 | Registers the add-note form's submit handler. |
| 132 | Prevents normal form submission from reloading the page. |
| 133 | Finds the text field. |
| 134 | Trims whitespace from the entered issue. |
| 135 | Ignores a blank note. |
| 136 | Adds a new open issue to the top of the log. |
| 137 | Saves the updated log locally. |
| 138 | Redraws the repair-log list. |
| 139 | Clears the text field after adding a note. |
| 140 | Ends the form submit handler. |
| 141 | Displays saved or initial repair-log entries on page load. |
| 142 | Ends the JavaScript section. |
| 143 | Closes the page body. |
| 144 | Closes the HTML document. |

## Transcript evidence used

- Episode 2, `1XYmltdE-NM.en.vtt`: 00:00:27–00:00:36 describes the bike not turning on or charging and the high-voltage battery reported at 0%.
- Episode 5, `-SyKlGfw_0k.en.vtt`: 00:00:34–00:00:55 mentions a 0% high-voltage battery, an onboard-charger replacement suggestion, and a reported 12V drain. These are attributed to the video, not treated as an independent diagnosis.
- Episode 11, `8j04GyMHxbg.en.vtt`: 00:00:01–00:00:25 describes that a replacement battery still did not restore charging or operation, with BMS discussion.
- Newest follow-up, `9quQG5sX0h0.en.vtt`: 00:00:22–00:00:27 reports 53% charge but continued no-charge/no-run symptoms and a suspected tamper fault; around 00:04:38–00:06:16 discusses module pairing/communication as a possibility.

The website paraphrases caption evidence and links to the videos; it does not reproduce transcripts.
