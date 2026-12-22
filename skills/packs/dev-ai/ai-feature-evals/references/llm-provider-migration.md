# Changing the model or provider

**A connection isn't compatibility.** A sign-in that works and one nice answer prove almost nothing. Settings, token limits and behaviour have to be tested again, even if no code changed.

## Empty answers from a reasoning model

The model thinks first, and in many APIs those hidden tokens come out of the same `max_tokens` as the answer.

- **Sign:** some questions get an empty reply, others are fine. The hard ones fail.
- **Look at:** `finish_reason` is `length`, many `completion_tokens`, empty `content`. Some providers show the thinking in a field such as `reasoning_content`.
- **Do:** raise the limit. In one case 500 was too little and 4,000 worked. Try 500, 2,000 and 4,000 with the **real** prompt, and print the reason, the lengths and the tokens.
- More tokens cost more and take longer. As a first guess, allow ten times the longest answer you expect. Then set the budget again.

Other settings differ as well: some of these models ignore or refuse `temperature`, and names of parameters change.

## Steps

1. Is this provider allowed for this data? `B4` and `AI-00` first.
2. Address, model name and key in the settings. Take the name from the provider's own list of models.
3. A short and a hard question with the present limit; look at `finish_reason`.
4. The whole eval set against the baseline, every case at least twice.
5. **Read answers side by side.** New models change tone and caution: a bot may start asking back instead of answering, and still pass.
6. Structure and tool calls: does the new one follow the schema as strictly?
7. Time and cost with real numbers.
8. The old one stays ready to switch back for a while.
9. README, `.env.example` and the decision record: what changed, why, with the numbers.

Fix the model's version if the provider allows it. A name that always points to the newest model can change behaviour overnight.
