# Contributing · 贡献指南

欢迎提交可复现的写作问题、方法论修正、翻译和测试。Please use a minimal synthetic example. Do not post private drafts, peer reviews, author identities, access credentials or unpublished results.

1. Describe the module, the request, the observed result and the expected behavior. If a journal rule matters, link to the relevant official guidance and note the date.
2. Keep the [skill entry point](research-paper-skill/SKILL.md) short. Put domain guidance into the relevant module. Preserve the option to audit without modifying files and the requirement to obtain approval before editing figures.
3. Keep sample numbers fictional and consistent across languages. Avoid invented literature references. State any extra runtime dependency.
4. Run `python3 -m unittest discover -s tests -v` from the project root. Include a brief before-and-after example or say what you checked manually.
5. Check that you have permission to share all contributions under the [project license](LICENSE).
