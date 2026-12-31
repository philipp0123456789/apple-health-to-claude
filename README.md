# Apple Health to AI

An iOS Shortcut that writes your Apple Health data to a text file in Dropbox, so an AI assistant can read it. I use it with Claude, but nothing in the shortcut is tied to Claude: ChatGPT, Gemini, Perplexity and Microsoft Copilot have Dropbox connectors too. No server and no paid export app.

```
food tracker / watch / ring → Apple Health → Shortcut → Dropbox → AI assistant
```

Some assistants can connect to Apple Health directly. If yours can, use that, it's less work. This is for everyone else. As of December 2026:

- **US only:** [Claude](https://support.claude.com/en/articles/11869619-use-claude-with-ios-apps) (beta, paid plans), [ChatGPT](https://help.openai.com/en/articles/20001036-health-in-chatgpt), [Perplexity](https://www.perplexity.ai/help-center/en/articles/14035438-what-is-perplexity-health) (Pro and Max) and [Microsoft Copilot](https://support.microsoft.com/en-us/microsoft-copilot/copilot-health) (Microsoft 365 subscribers)
- **Announced:** [Gemini](https://blog.google/innovation-and-ai/products/gemini-app/connected-apps/)
- **Has a connector, but I don't know in which countries it works:** [Grok Bot](https://9to5mac.com/2026/12/04/grok-bot-adding-apple-health-integration-in-latest-update/) and Meta's Muse

## Setup

**1. Prepare your iPhone**

- Create a free Dropbox account and sign in to the Dropbox app. A separate, empty account is best, because the assistant can then only see this one file.
- Turn on Settings → Apps → Shortcuts → Advanced → **Allow Sharing Large Amounts of Data**.

**2. Add the shortcut**

Download [`Health to Dropbox.shortcut`](https://github.com/philipp0123456789/apple-health-to-claude/raw/main/Health%20to%20Dropbox.shortcut) on your iPhone, open it from the Files app and tap **Add Shortcut**.

**3. Run it once by hand**

- iOS asks for Health access for each metric. Select it and allow it. If you're asked how much data to share, choose all of it.
- Sign in to Dropbox when asked.
- When iOS asks whether the shortcut may save health samples to Dropbox, tap **Always Allow**.

You should now have `health.txt` in your Dropbox. It should look like [this example](example/health.txt) and end with `@END`.

**4. Automate it**

In Shortcuts → Automation, create an automation that runs the shortcut and set it to **Run Immediately**. Any trigger works, so pick what fits your day. I use two **App** automations:

- My food tracker **is closed**
- Claude **is opened** (use the app of your own assistant here)

Health data can only be read while the iPhone is unlocked, so a trigger that fires while you're using the phone is more reliable than a fixed time. Closing the food tracker exports a meal right after you log it, and opening the assistant refreshes everything else, like steps, just before you ask.

**5. Connect your assistant**

I've only tested Claude. The rest is what the official help pages said on December 31, 2026.

| Assistant | Dropbox connector | Good to know |
|---|---|---|
| Claude | [Yes](https://help.dropbox.com/integrations/connect-dropbox-to-claude) | Tested in the iPhone app on Claude Pro. |
| ChatGPT | [Yes](https://help.dropbox.com/integrations/chatGPT-app) | Depends on [your plan and region](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt). |
| Gemini | [Yes](https://help.dropbox.com/integrations/gemini-app) | English only, personal accounts, 18+. Dropbox says US only, [Google](https://support.google.com/gemini/table/17434654?hl=en) doesn't mention that limit. Google doesn't list the mobile app. |
| Perplexity | [Yes](https://www.perplexity.ai/help-center/en/articles/13060839-using-the-dropbox-connector) | Pro and higher. Doesn't work in the mobile app. |
| Microsoft Copilot | [Yes](https://help.dropbox.com/integrations/copilot-app) | Needs Copilot Cowork. |
| Anything else | | If it accepts files, attach `health.txt` to the chat yourself. |

**With Claude:**

- Add Dropbox under Connectors on claude.ai.
- Create a Project and paste [`project-instructions.md`](project-instructions.md) into its instructions. Fill in your own goals.
- When Claude asks for permission, allow reading permanently, but leave changing and deleting on "ask".
- If Claude can't find the file, turn on Dropbox in the chat under + → Connectors.

**With another assistant:** connect Dropbox in its settings and paste the same instructions into a project or the custom instructions. If it has neither, send them as your first message.

Then ask something like "What's left for today?". If you try one of the untested ones, please open an issue and tell me how it went.

## Metrics

The shortcut exports ten: calories, protein, carbs, fat, fiber, steps, active calories, weight, resting heart rate and sleep.

Why only ten? A metric without any data stops the whole shortcut, and iOS asks for access to each one separately. So I kept it to common ones, and you add what you have. Shortcuts can read 154 in total, all listed in [METRICS.md](METRICS.md). My own version uses 50.

Each one is a block of three actions: *Find Health Samples*, *Text*, *Add to Variable*.

- **Remove a metric:** delete its three actions.
- **Add a metric:** duplicate a block, then change the type and the name after `@`. In the new *Text* action, make sure the variables point to the new *Find Health Samples* action.
- **Group by Day** only adds things up. Use it for calories or steps, never for weight or heart rate: readings of 60 and 80 would become 140.
- **Limit** counts single readings, not days. Don't combine it with Group by Day, or your totals will be too low.

If you wear a watch or a ring, steps and active calories can be counted twice. To fix that, add the filter *Source is (your device)* to those two blocks.

You can also edit the list in [`build.py`](build.py) and build your own version on a Mac.

## Troubleshooting

| Problem | Fix |
|---|---|
| "No Samples Found" | You have no data for the metric it names, or Shortcuts isn't allowed to read it. Allow it in the Health app or delete the block. One empty metric stops the whole shortcut. |
| "Tap to run" notification | The iPhone was locked. Health can't be read then. Tap Continue. |
| The assistant shows old numbers | The export takes a few seconds after you open the app. Ask it to read the file again. |
| The run takes minutes | Too many readings. Lower the limit or the number of days. |

## Limitations

- No workouts and no individual foods.
- Every read counts toward your usage limit, so keep the file small.
- Tested on a real iPhone with iOS 27.3: all ten metrics arrived in Dropbox and Claude could read them. The file was about 10 KB. The automations and the Project were tested on Claude Pro with a larger version of the same shortcut.
- It's new, so there is no long-term experience yet.

## Privacy

Your health data is stored in your Dropbox as plain text, and whatever your assistant reads is sent to the company behind it. Remove any metric you don't want there.

Check whether that company trains on it. OpenAI, for example, may use information from connected apps on ChatGPT Free, Go, Plus and Pro if "Improve the model for everyone" is on ([help page](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt)).

Don't post your own `health.txt` in an issue.

This is not medical advice. The project is not affiliated with Apple, Dropbox or any of the AI companies.

## License

[MIT](LICENSE)
