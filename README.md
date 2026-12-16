# You're early. Have a seat.

This profile is a coding interview. Nobody is watching, and you can leave whenever you like.

**You have a list of meetings, each with a start and an end time. How many rooms do you need?**

<details>
<summary><b>What would you ask me first?</b></summary>
<br>

Good questions: *Can one meeting start the moment another ends? Is the list sorted? Could it be empty?*

Yes, no, and yes. Asking isn't stalling. It's the first thing I'm listening for.

</details>

<details>
<summary><b>Give me the simple answer</b></summary>
<br>

Each time a meeting starts, count how many are running. The biggest count is your answer. With *n* meetings that takes about *n²* steps.

Say this one out loud, even if you know a better one. Skip it and you sound like you memorised the next part.

</details>

<details>
<summary><b>Now make it faster</b></summary>
<br>

You don't need to know *which* meeting ended. Only that one did.

```python
def rooms_needed(meetings):
    starts = sorted(start for start, _ in meetings)
    ends = sorted(end for _, end in meetings)
    rooms = freed = 0
    for start in starts:
        if ends[freed] <= start:
            freed += 1      # someone just left: take their room
        else:
            rooms += 1      # everyone is still talking: open a new one
    return rooms
```

Sorting is the slow part, so it's *n log n*.

</details>

<details>
<summary><b>One more thing. Which room does each meeting go in?</b></summary>
<br>

That trick just stopped working. There's always one more thing.

[Answer this one out loud →](https://app.toughtongueai.com/run/6aebeb6d2e5d38b62da51a78)

</details>

### How did that feel?

Easy, probably. You were reading. Now try it with someone asking "why?" while you type.

**[Find your level](https://app.toughtongueai.com/run/6aebeb5f2e5d38b62da51a72)** &nbsp;·&nbsp; **[Learn the 14 patterns](https://app.toughtongueai.com/collections/6aebec6f2e5d38b62da51a9e)** &nbsp;·&nbsp; **[Face the interviewer](https://app.toughtongueai.com/run/6aebeb65f6b34f96bee7b9f0)**

---

### Do you have any questions for me?

<details>
<summary><b>Who are you?</b></summary>
<br>

Mayank. I build the interviewer. I'm CTO at [Tough Tongue AI](https://www.toughtongueai.com), where our voice agents also call leads, demo products, screen candidates and train sales teams.

</details>

<details>
<summary><b>What's your team like?</b></summary>
<br>

Some people, and a lot of coding agents. The agents write fast, sound certain, and aren't allowed to merge. These are [their house rules](https://gist.github.com/096ae4545f89806038e0c331627164aa).

</details>

<details>
<summary><b>Can I see some code?</b></summary>
<br>

- [toughtongue-skills](https://github.com/tough-tongue/toughtongue-skills) teaches your coding agent to build voice agents.
- [voice-ai-quickstart](https://github.com/tough-tongue/voice-ai-quickstart) has starter apps, and a [demo](https://ttai-marketing-agent-demo.vercel.app/) where the agent drives the page.

Most of the rest is private.

</details>

<details>
<summary><b>What do you do when you're not working?</b></summary>
<br>

Run servers at home that nobody asked for, write Rust for very small screens, and [blog about it](https://alice-bob.tech).

</details>

<details>
<summary><b>When will I hear back?</b></summary>
<br>

Faster than from most companies: [dsculptor@altmails.com](mailto:dsculptor@altmails.com).

</details>
