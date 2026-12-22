# The model list of a provider is wrong

The picker doesn't read its list from `config.yaml`. It asks the provider and keeps the answer in `provider_models_cache.json` in the home of the profile (1 hour fresh, up to 7 days as a stand-in). If the question fails, it shows a list that is built into Hermes.

**So:** a list that is exactly the built-in one means "couldn't ask", not "your plan has only these". A model that is on the list isn't proof that your key may use it either.

## Steps

1. Ask again: `hermes model --refresh`, or `/model --refresh` in a chat. Do it in each profile; every home has its own list.
2. Still wrong: does the provider answer at all? Ask its `/v1/models` address with the key, without printing the key.

   | Answer | Meaning |
   |---|---|
   | 401 | Wrong key, or a key for another address of the same provider |
   | "Not supported" | The key works, but this address has no list. Common with flat-rate plans |
   | A list without your model | Look up the exact name in the provider's documentation |

3. The model works even if the picker doesn't show it: `hermes config set model.default <exact name>`, then one test question.

Never edit the cache file by hand. Its entries are tied to the key, and a wrong one is thrown away silently.

A flat-rate or token plan often needs its own address or its own provider name. The provider's page for that plan decides, not the general one.

Checked in version 1.0.6, 2026-12-22.
